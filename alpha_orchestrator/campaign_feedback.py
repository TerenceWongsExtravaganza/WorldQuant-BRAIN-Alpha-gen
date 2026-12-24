"""Deterministic feedback that turns campaign results into the next round.

Later campaign rounds used to receive raw candidate trees and metric dicts,
with no link between a failure and the lever that usually fixes it.  This
module produces a compact, readable result table, a rule-based diagnosis for
each simulated candidate, the round's exploit/explore split, and the catalog
evidence already grounded in earlier rounds so the planner does not have to
search for it again.
"""

from __future__ import annotations

import math
import os
from typing import Any

from .models import (
    CampaignReport,
    EvaluationDecision,
    EvaluationThresholds,
    SimulationOutcome,
)

DEFAULT_REFINEMENT_SHARE = 0.6
DEFAULT_SIGN_FLIP_SHARPE = -0.5
SMOOTHING_WINDOWS = (5, 10)
MAX_TABLE_ROWS = 40


def _float_env(name: str, default: float) -> float:
    try:
        value = float(os.environ.get(name, "").strip() or default)
    except ValueError:
        return default
    return value if math.isfinite(value) else default


def refinement_share() -> float:
    """Share of each later round spent refining the best candidates."""

    return min(1.0, max(0.0, _float_env(
        "ALPHA_CAMPAIGN_REFINEMENT_SHARE", DEFAULT_REFINEMENT_SHARE
    )))


def sign_flip_sharpe_threshold() -> float:
    """Sharpe below which a candidate is retested with its sign inverted."""

    return min(0.0, _float_env(
        "ALPHA_CAMPAIGN_SIGN_FLIP_SHARPE", DEFAULT_SIGN_FLIP_SHARPE
    ))


def refinement_slots(batch_size: int, *, has_parents: bool) -> int:
    if not has_parents or batch_size <= 0:
        return 0
    return max(1, min(batch_size, round(batch_size * refinement_share())))


def _number(value: Any) -> float | None:
    try:
        number = float(value)
    except (TypeError, ValueError):
        return None
    return number if math.isfinite(number) else None


def _metric(metrics: dict[str, Any], name: str) -> float | None:
    return _number(metrics.get(name))


def _test_value(outcome: SimulationOutcome | None, name: str) -> float | None:
    if outcome is None:
        return None
    for test in outcome.tests:
        if str(test.get("name", "")).upper() == name:
            return _number(test.get("value"))
    return None


def failed_checks(outcome: SimulationOutcome | None) -> list[str]:
    if outcome is None:
        return []
    return [
        str(test.get("name", "UNKNOWN"))
        for test in outcome.tests
        if str(test.get("result", "")).upper() == "FAIL"
    ]


def yearly_sharpes(outcome: SimulationOutcome | None) -> list[float]:
    if outcome is None:
        return []
    records = (outcome.raw_result or {}).get("yearly_stats") or []
    if not isinstance(records, list):
        return []
    values = []
    for record in records:
        if isinstance(record, dict):
            sharpe = _number(record.get("sharpe"))
            if sharpe is not None:
                values.append(round(sharpe, 2))
    return values


def risk_neutralized_sharpe(metrics: dict[str, Any]) -> float | None:
    section = metrics.get("riskNeutralized")
    if isinstance(section, dict):
        return _number(section.get("sharpe"))
    return None


def holdings(metrics: dict[str, Any]) -> int | None:
    longs = _number(metrics.get("longCount"))
    shorts = _number(metrics.get("shortCount"))
    if longs is None or shorts is None:
        return None
    return int(longs + shorts)


def universe_size(universe: str | None) -> int | None:
    digits = "".join(char for char in str(universe or "") if char.isdigit())
    return int(digits) if digits else None


def diagnose(
    decision: EvaluationDecision,
    outcome: SimulationOutcome | None,
    thresholds: EvaluationThresholds | None = None,
    *,
    universe: str | None = None,
) -> list[str]:
    """Map each measured weakness to the lever that usually addresses it."""

    limits = thresholds or EvaluationThresholds()
    metrics = decision.metrics
    sharpe = _metric(metrics, "sharpe")
    fitness = _metric(metrics, "fitness")
    turnover = _metric(metrics, "turnover")
    checks = {name.upper() for name in failed_checks(outcome)}
    advice: list[str] = []

    if outcome is not None and not outcome.success:
        return ["simulation failed; check field coverage or expression errors"]
    if sharpe is not None and sharpe <= sign_flip_sharpe_threshold():
        advice.append(
            "consistently wrong sign: test reverse(...) before other changes"
        )
    elif sharpe is not None and abs(sharpe) < 0.5:
        advice.append(
            "near-zero Sharpe: the measurement barely carries the effect; "
            "prefer a different field or construction over tuning"
        )
    if turnover is not None and turnover > limits.max_turnover:
        advice.append(
            f"turnover {turnover:.2f} too high: smooth with "
            "ts_decay_linear(x, 5-10) or ts_mean, lengthen lookbacks, or "
            "raise decay"
        )
    elif turnover is not None and turnover < limits.min_turnover:
        advice.append(
            "turnover too low: the signal barely updates; use a faster "
            "change measure such as ts_delta or a shorter window"
        )
    if (
        sharpe is not None
        and fitness is not None
        and sharpe >= limits.min_sharpe * 0.8
        and fitness < limits.min_fitness
    ):
        advice.append(
            "Sharpe is close but fitness is low: returns are too small for "
            "the turnover; reduce turnover or concentrate the signal "
            "(rank, group_rank, trade_when)"
        )
    if checks & {"LOW_2Y_SHARPE", "IS_LADDER_SHARPE"}:
        advice.append(
            "recent performance decays: test a shorter horizon or a fresher "
            "data source for the same concept"
        )
    if checks & {"LOW_SUB_UNIVERSE_SHARPE"}:
        advice.append(
            "leans on smaller, less liquid stocks: the Sharpe drops in the "
            "more liquid sub-universe. Remove small-stock tilts (dividing by "
            "cap, price or volume), improve coverage of liquid stocks, or "
            "design the signal for a more liquid universe"
        )
    held = holdings(metrics)
    size = universe_size(universe)
    thin = held is not None and size is not None and held < 0.6 * size
    if thin or checks & {"LOW_COVERAGE"}:
        coverage = f"holds only {held} of {size} names" if thin else "sparse data"
        advice.append(
            f"{coverage}: fill gaps with ts_backfill(x, 20-60) or "
            "group_backfill before ranking; this is usually what causes "
            "CONCENTRATED_WEIGHT"
        )
    elif checks & {"CONCENTRATED_WEIGHT"}:
        advice.append(
            "weights too concentrated: wrap in rank, winsorize, or lower "
            "truncation"
        )
    neutral_sharpe = risk_neutralized_sharpe(metrics)
    if (
        sharpe is not None
        and neutral_sharpe is not None
        and sharpe >= 0.5
        and neutral_sharpe < 0.5 * sharpe
    ):
        advice.append(
            f"risk-neutralized Sharpe is only {neutral_sharpe:.2f}: most of "
            "the return is common risk-factor exposure; isolate the "
            "idiosyncratic part (group_neutralize by subindustry, or "
            "subtract the group mean) instead of strengthening the raw signal"
        )
    self_corr = _test_value(outcome, "SELF_CORRELATION")
    prod_corr = _test_value(outcome, "PROD_CORRELATION")
    if (self_corr is not None and self_corr >= limits.max_self_correlation) or (
        prod_corr is not None and prod_corr > limits.max_production_correlation
    ):
        advice.append(
            "too correlated with existing alphas: change the field or "
            "dataset, not the window"
        )
    years = yearly_sharpes(outcome)
    if len(years) >= 4 and sum(1 for value in years if value < 0) >= len(years) / 3:
        advice.append(
            "unstable across years: look for a regime condition "
            "(trade_when) or a more robust measurement"
        )
    if decision.accepted:
        advice.append("passes all gates: confirm with one robustness variant")
    if not advice:
        advice.append(
            "no single dominant weakness: refine construction "
            "(normalization, grouping, smoothing) around this expression"
        )
    return advice


def _round(value: float | None, digits: int = 3) -> float | None:
    return None if value is None else round(value, digits)


def result_rows(
    campaign_report: CampaignReport,
    *,
    score: Any,
    thresholds: EvaluationThresholds | None = None,
) -> list[dict[str, Any]]:
    """One compact row per simulated candidate, best first."""

    rows: list[dict[str, Any]] = []
    flipped = sign_flip_lineage(campaign_report)
    for report in campaign_report.rounds:
        candidates = {
            item.id: item
            for item in (report.proposal.candidates if report.proposal else [])
        }
        compiled = {item.candidate.id: item for item in report.compiled}
        outcomes = {item.candidate_id: item for item in report.simulations}
        for decision in report.evaluations:
            candidate = candidates.get(decision.candidate_id)
            outcome = outcomes.get(decision.candidate_id)
            compiled_item = compiled.get(decision.candidate_id)
            fastexpr = (
                (outcome.fastexpr if outcome else None)
                or (compiled_item.fastexpr if compiled_item else None)
                or ""
            )
            metrics = decision.metrics
            rows.append(
                {
                    "in_sign_flip_lineage": decision.candidate_id in flipped,
                    "iteration": report.run.iteration_number,
                    "candidate_id": decision.candidate_id,
                    "parent_candidate_id": (
                        candidate.parent_candidate_id if candidate else None
                    ),
                    "variation_type": (
                        candidate.variation_type if candidate else None
                    ),
                    "fastexpr": fastexpr,
                    "settings": (
                        candidate.settings.model_dump(mode="json")
                        if candidate
                        else None
                    ),
                    "accepted": decision.accepted,
                    "score": round(float(score(decision)), 3),
                    "sharpe": _round(_metric(metrics, "sharpe")),
                    "risk_neutralized_sharpe": _round(
                        risk_neutralized_sharpe(metrics)
                    ),
                    "holdings": holdings(metrics),
                    "fitness": _round(_metric(metrics, "fitness")),
                    "turnover": _round(_metric(metrics, "turnover")),
                    "returns": _round(_metric(metrics, "returns")),
                    "drawdown": _round(_metric(metrics, "drawdown")),
                    "self_correlation": _round(
                        _test_value(outcome, "SELF_CORRELATION")
                    ),
                    "prod_correlation": _round(
                        _test_value(outcome, "PROD_CORRELATION")
                    ),
                    "failed_checks": failed_checks(outcome),
                    "yearly_sharpe": yearly_sharpes(outcome),
                    "diagnosis": diagnose(
                        decision,
                        outcome,
                        thresholds,
                        universe=(
                            candidate.settings.universe if candidate else None
                        ),
                    ),
                }
            )
    rows.sort(key=lambda row: row["score"], reverse=True)
    return rows[:MAX_TABLE_ROWS]


def sign_flip_lineage(campaign_report: CampaignReport) -> set[str]:
    """Candidate IDs that are sign flips or descend from one."""

    parents: dict[str, str | None] = {}
    flips: set[str] = set()
    for report in campaign_report.rounds:
        for candidate in report.proposal.candidates if report.proposal else []:
            parents[candidate.id] = candidate.parent_candidate_id
            if candidate.variation_type == "sign_flip":
                flips.add(candidate.id)
    lineage: set[str] = set()
    for candidate_id in parents:
        current: str | None = candidate_id
        seen: set[str] = set()
        while current and current not in seen:
            if current in flips:
                lineage.add(candidate_id)
                break
            seen.add(current)
            current = parents.get(current)
    return lineage


def direction_warning(rows: list[dict[str, Any]]) -> str | None:
    """Say so when the best results only exist with the sign inverted."""

    best = refinement_parents(rows, limit=1)
    if not best or not best[0]["in_sign_flip_lineage"]:
        return None
    if best[0]["sharpe"] is None or best[0]["sharpe"] <= 0:
        return None
    return (
        "DIRECTION WARNING: the best result so far (Sharpe "
        f"{best[0]['sharpe']}) comes from inverting the hypothesis's stated "
        "direction, so the thesis as written is contradicted by the data. "
        "Keep the empirically positive sign in every candidate; do not "
        "reintroduce the original direction. Treat the stated direction as "
        "falsified when interpreting this campaign."
    )


# Regions where test runs showed trading costs dominate: flipping a losing
# alpha's sign did not mirror its Sharpe, so both directions lost.
COST_SENSITIVE_REGIONS = {"CHN"}


def cost_sensitive_region_note(rows: list[dict[str, Any]]) -> str | None:
    """Tell the planner to keep turnover low in cost-heavy regions."""

    regions = {
        str((row.get("settings") or {}).get("region", "")).upper() for row in rows
    }
    hit = sorted(regions & COST_SENSITIVE_REGIONS)
    if not hit:
        return None
    return (
        f"COST WARNING ({', '.join(hit)}): results here are dominated by "
        "trading costs. Flipping a losing alpha's sign usually still loses, so "
        "a negative Sharpe is not evidence for the opposite direction. Keep "
        "turnover below about 0.15 from the start: use long windows (60+ days), "
        "ts_decay_linear smoothing, and slow-moving fundamental or estimate "
        "data rather than daily price or flow signals."
    )


def refinement_parents(
    rows: list[dict[str, Any]],
    *,
    limit: int = 2,
) -> list[dict[str, Any]]:
    """The best simulated candidates worth refining, at most one per expression."""

    parents: list[dict[str, Any]] = []
    seen: set[str] = set()
    for row in rows:
        if not row["fastexpr"] or row["sharpe"] is None:
            continue
        if row["fastexpr"] in seen:
            continue
        seen.add(row["fastexpr"])
        parents.append(row)
        if len(parents) >= limit:
            break
    return parents


def grounded_catalog(campaign_report: CampaignReport) -> dict[str, Any]:
    """Datasets, fields, and operators that already compiled in this campaign."""

    datasets: set[str] = set()
    fields: set[str] = set()
    operators: set[str] = set()
    for report in campaign_report.rounds:
        for item in report.compiled:
            datasets.update(item.dataset_ids)
            fields.update(item.field_ids)
            operators.update(item.operator_names)
    return {
        "dataset_ids": sorted(datasets),
        "field_ids": sorted(fields),
        "operator_names": sorted(operators),
    }

