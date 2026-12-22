"""Budgeted BRAIN simulation execution and deterministic evaluation."""

from __future__ import annotations

import logging
import math
import os
from dataclasses import dataclass
from typing import Any, Callable, Iterable

import pandas as pd

from .fastexpr import FastExprCompiler
from .models import (
    AlphaCandidate,
    CompiledCandidate,
    EvaluationDecision,
    EvaluationThresholds,
    RunStatus,
    SimulationOutcome,
    SimulationPolicy,
)

logger = logging.getLogger(__name__)


class SimulationBudgetExceeded(RuntimeError):
    pass


@dataclass
class SimulationBudget:
    policy: SimulationPolicy
    candidates_used: int = 0
    requests_used: int = 0

    def reserve(self, candidate_count: int) -> None:
        if candidate_count < 1:
            return
        requests = math.ceil(
            candidate_count / self.policy.max_multi_simulation_size
        )
        if self.candidates_used + candidate_count > self.policy.max_candidates_per_run:
            raise SimulationBudgetExceeded(
                "candidate budget exceeded: "
                f"{self.candidates_used + candidate_count} > "
                f"{self.policy.max_candidates_per_run}"
            )
        if self.requests_used + requests > self.policy.max_simulation_requests:
            raise SimulationBudgetExceeded(
                "simulation-request budget exceeded: "
                f"{self.requests_used + requests} > "
                f"{self.policy.max_simulation_requests}"
            )
        self.candidates_used += candidate_count
        self.requests_used += requests


def _json_safe(value: Any) -> Any:
    if isinstance(value, pd.DataFrame):
        return _json_safe(value.to_dict(orient="records"))
    if isinstance(value, pd.Series):
        return _json_safe(value.to_dict())
    if isinstance(value, dict):
        return {str(key): _json_safe(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [_json_safe(item) for item in value]
    try:
        if pd.isna(value):
            return None
    except (TypeError, ValueError):
        pass
    if isinstance(value, float) and not math.isfinite(value):
        return None
    if type(value).__module__.startswith("numpy") and hasattr(value, "item"):
        return _json_safe(value.item())
    return value


_KEY_SETTINGS = (
    "region",
    "universe",
    "delay",
    "decay",
    "neutralization",
    "truncation",
    "pasteurization",
    "nanHandling",
    "maxTrade",
)
# testPeriod is left out: BRAIN does not echo it back in simulate results.


def _simulation_key(simulate_data: dict[str, Any]) -> str:
    """Identify a simulation by its expression and settings.

    The same expression can run under several settings in one batch, so
    matching results by expression alone mixes those results up.
    """

    settings = simulate_data.get("settings") or {}
    normalized = []
    for name in _KEY_SETTINGS:
        value = settings.get(name)
        if isinstance(value, bool) or value is None:
            normalized.append(str(value))
        elif isinstance(value, (int, float)):
            normalized.append(repr(float(value)))
        else:
            normalized.append(str(value).strip().upper())
    return str(simulate_data.get("regular", "")) + "|" + "|".join(normalized)


def _correlation_timeout() -> float | None:
    raw = os.getenv("ALPHA_CORRELATION_TIMEOUT_SECONDS", "").strip()
    if not raw:
        return None
    try:
        return max(float(raw), 1.0)
    except ValueError:
        logger.warning("Ignoring ALPHA_CORRELATION_TIMEOUT_SECONDS=%r", raw)
        return None


def average_holdings(metrics: dict[str, Any]) -> float | None:
    """Average long plus short positions, when BRAIN reports both."""

    try:
        return float(metrics["longCount"]) + float(metrics["shortCount"])
    except (KeyError, TypeError, ValueError):
        return None


class BrainExecutor:
    def __init__(
        self,
        *,
        session: Any,
        compiler: FastExprCompiler,
        policy: SimulationPolicy | None = None,
        thresholds: EvaluationThresholds | None = None,
    ) -> None:
        self.session = session
        # Correlation checks are slow and rate-limited, so they run only for
        # alphas that already clear these gates.
        self.thresholds = thresholds or EvaluationThresholds()
        self.policy = policy or SimulationPolicy.from_env()
        self.compiler = compiler
        self.budget = SimulationBudget(self.policy)
        self._seen_hashes: set[str] = set()
        # Simulations actually sent to BRAIN, including single-alpha retries.
        self.attempts = 0

    def compile_candidates(
        self,
        candidates: Iterable[AlphaCandidate],
    ) -> list[CompiledCandidate]:
        compiled: list[CompiledCandidate] = []
        for candidate in candidates:
            item = self.compiler.compile(candidate)
            if item.expression_hash in self._seen_hashes:
                continue
            self._seen_hashes.add(item.expression_hash)
            compiled.append(item)
        return compiled

    def simulate(
        self,
        candidates: Iterable[AlphaCandidate],
        *,
        include_correlations: bool = True,
        include_yearly_stats: bool = True,
        progress_callback: Callable[[str, int, int], None] | None = None,
        max_retries: int | None = None,
    ) -> list[SimulationOutcome]:
        import ace_lib as ace

        compiled = self.compile_candidates(candidates)
        self.budget.reserve(len(compiled))
        if not compiled:
            return []

        alpha_payloads = []
        by_expression: dict[str, CompiledCandidate] = {}
        for item in compiled:
            settings = item.candidate.settings
            payload = ace.generate_alpha(
                regular=item.fastexpr,
                region=settings.region,
                universe=settings.universe,
                delay=settings.delay,
                decay=settings.decay,
                neutralization=settings.neutralization,
                truncation=settings.truncation,
                pasteurization=settings.pasteurization,
                test_period=settings.test_period,
                unit_handling=settings.unit_handling,
                nan_handling=settings.nan_handling,
                max_trade=settings.max_trade,
            )
            alpha_payloads.append(payload)
            by_expression[_simulation_key(payload)] = item

        simulation_config = {
            **ace.DEFAULT_CONFIG,
            "get_stats": include_yearly_stats,
            "check_self_corr": False,
            "check_prod_corr": False,
        }
        results = ace.simulate_alpha_list_multi(
            self.session,
            alpha_payloads,
            limit_of_concurrent_simulations=self.policy.max_concurrent_simulations,
            limit_of_multi_simulations=self.policy.max_multi_simulation_size,
            simulation_config=simulation_config,
            progress_callback=progress_callback,
            show_progress=progress_callback is None,
        )
        outcomes = self._outcomes(results, by_expression)

        # BRAIN cancels every alpha in a multi-simulation when one of them is
        # invalid. Retry the alphas that produced no result one at a time,
        # once, so a single bad expression cannot waste its whole batch.
        succeeded = {
            item.candidate_id for item in outcomes if item.success
        }
        retry = [
            payload
            for payload, item in zip(alpha_payloads, compiled)
            if item.candidate.id not in succeeded
        ]
        self.attempts += len(alpha_payloads)
        if max_retries is not None:
            retry = retry[: max(0, max_retries)]
        if retry and len(compiled) > 1:
            self.attempts += len(retry)
            retried = self._outcomes(
                ace.simulate_alpha_list(
                    self.session,
                    retry,
                    limit_of_concurrent_simulations=(
                        self.policy.max_concurrent_simulations
                    ),
                    simulation_config=simulation_config,
                    show_progress=False,
                ),
                by_expression,
            )
            replaced = {item.candidate_id: item for item in retried}
            outcomes = [
                replaced.pop(item.candidate_id, item) for item in outcomes
            ] + list(replaced.values())
        if include_correlations:
            self._add_correlations(ace, outcomes)
        return outcomes

    def passes_quality_gates(self, outcome: SimulationOutcome) -> bool:
        """True when Sharpe, fitness and turnover clear the thresholds and no
        BRAIN check failed."""

        if not outcome.success:
            return False
        metrics = outcome.metrics
        try:
            sharpe = float(metrics.get("sharpe"))
            fitness = float(metrics.get("fitness"))
            turnover = float(metrics.get("turnover"))
        except (TypeError, ValueError):
            return False
        limits = self.thresholds
        held = average_holdings(metrics)
        if held is not None and held < limits.min_holdings:
            return False
        if limits.require_no_failed_tests and any(
            str(test.get("result", "")).upper() == "FAIL" for test in outcome.tests
        ):
            return False
        return (
            sharpe >= limits.min_sharpe
            and fitness >= limits.min_fitness
            and limits.min_turnover <= turnover <= limits.max_turnover
        )

    def _add_correlations(self, ace: Any, outcomes: list[SimulationOutcome]) -> None:
        """Check self and production correlation for alphas worth submitting.

        An alpha that already fails Sharpe, fitness or turnover is rejected
        whatever its correlation, so asking BRAIN about it only spends rate
        limit. Each check has a time limit (ace_lib.CORRELATION_TIMEOUT_SECONDS,
        or ALPHA_CORRELATION_TIMEOUT_SECONDS) and reports PENDING when BRAIN
        does not answer in time.
        """

        timeout = _correlation_timeout()
        for outcome in outcomes:
            if not self.passes_quality_gates(outcome):
                continue
            records = []
            for check, threshold in (
                (ace.check_self_corr_test, self.thresholds.max_self_correlation),
                (
                    ace.check_prod_corr_test,
                    self.thresholds.max_production_correlation,
                ),
            ):
                try:
                    frame = check(
                        self.session,
                        outcome.alpha_id,
                        threshold=threshold,
                        timeout=timeout,
                    )
                    records.extend(_json_safe(frame) or [])
                except Exception as exc:  # keep the run going
                    logger.warning(
                        "Correlation check failed for %s: %s", outcome.alpha_id, exc
                    )
            names = {str(item.get("name", "")).upper() for item in records}
            outcome.tests = [
                test
                for test in outcome.tests
                if str(test.get("name", "")).upper() not in names
            ] + records

    @staticmethod
    def _outcomes(
        results: list[dict[str, Any]],
        by_expression: dict[str, CompiledCandidate],
    ) -> list[SimulationOutcome]:
        outcomes: list[SimulationOutcome] = []
        for result in results:
            simulate_data = result.get("simulate_data") or {}
            compiled_item = by_expression.get(_simulation_key(simulate_data))
            if compiled_item is None:
                continue
            stats_records = _json_safe(result.get("is_stats"))
            metrics = stats_records[0] if stats_records else {}
            outcomes.append(
                SimulationOutcome(
                    candidate_id=compiled_item.candidate.id,
                    expression_hash=compiled_item.expression_hash,
                    fastexpr=compiled_item.fastexpr,
                    alpha_id=result.get("alpha_id"),
                    success=result.get("alpha_id") is not None,
                    metrics=metrics,
                    tests=_json_safe(result.get("is_tests")) or [],
                    train=_json_safe(result.get("train")) or {},
                    test=_json_safe(result.get("test")) or {},
                    raw_result={
                        "yearly_stats": _json_safe(result.get("stats")),
                        "pnl": _json_safe(result.get("pnl")),
                        "simulate_data": _json_safe(simulate_data),
                    },
                )
            )
        return outcomes


class DeterministicEvaluator:
    def __init__(
        self,
        thresholds: EvaluationThresholds | None = None,
    ) -> None:
        self.thresholds = thresholds or EvaluationThresholds()

    def evaluate(self, outcome: SimulationOutcome) -> EvaluationDecision:
        reasons: list[str] = []
        metrics = outcome.metrics
        if not outcome.success:
            reasons.append("simulation did not produce a BRAIN alpha ID")

        sharpe = metrics.get("sharpe")
        fitness = metrics.get("fitness")
        turnover = metrics.get("turnover")
        if sharpe is None or float(sharpe) < self.thresholds.min_sharpe:
            reasons.append(
                f"Sharpe {sharpe!r} is below {self.thresholds.min_sharpe}"
            )
        if fitness is None or float(fitness) < self.thresholds.min_fitness:
            reasons.append(
                f"fitness {fitness!r} is below {self.thresholds.min_fitness}"
            )
        if turnover is None:
            reasons.append("turnover was not reported")
        elif not (
            self.thresholds.min_turnover
            <= float(turnover)
            <= self.thresholds.max_turnover
        ):
            reasons.append(
                f"turnover {turnover!r} is outside "
                f"{self.thresholds.min_turnover}..{self.thresholds.max_turnover}"
            )

        held = average_holdings(metrics)
        if held is not None and held < self.thresholds.min_holdings:
            reasons.append(
                f"holds {held:g} stocks on average, below "
                f"{self.thresholds.min_holdings}"
            )

        failed_tests = [
            test
            for test in outcome.tests
            if str(test.get("result", "")).upper() == "FAIL"
        ]
        if self.thresholds.require_no_failed_tests and failed_tests:
            names = [str(test.get("name", "UNKNOWN")) for test in failed_tests]
            reasons.append("failed BRAIN tests: " + ", ".join(names))

        for test in outcome.tests:
            name = str(test.get("name", "")).upper()
            value = test.get("value")
            # BRAIN always lists checks such as DATA_DIVERSITY as PENDING;
            # only a correlation check that timed out blocks acceptance.
            if name in {"SELF_CORRELATION", "PROD_CORRELATION"} and str(
                test.get("result", "")
            ).upper() == "PENDING":
                reasons.append(
                    f"{name.lower().replace('_', ' ')} check timed out; "
                    "re-check it on BRAIN before submitting"
                )
                continue
            if value is None:
                continue
            if (
                name == "SELF_CORRELATION"
                and float(value) >= self.thresholds.max_self_correlation
            ):
                reasons.append(
                    f"self correlation {value} exceeds "
                    f"{self.thresholds.max_self_correlation}"
                )
            if (
                name == "PROD_CORRELATION"
                and float(value) > self.thresholds.max_production_correlation
            ):
                reasons.append(
                    f"production correlation {value} exceeds "
                    f"{self.thresholds.max_production_correlation}"
                )

        accepted = outcome.success and not reasons
        return EvaluationDecision(
            candidate_id=outcome.candidate_id,
            alpha_id=outcome.alpha_id,
            accepted=accepted,
            status=RunStatus.ACCEPTED if accepted else RunStatus.REJECTED,
            reasons=reasons or ["all configured deterministic gates passed"],
            metrics=metrics,
            evaluator_version="1.0",
            thresholds=self.thresholds.model_dump(mode="json"),
        )
