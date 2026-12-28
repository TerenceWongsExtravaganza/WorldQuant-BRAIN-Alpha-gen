"""Manager-agent planning and code-controlled research orchestration."""

from __future__ import annotations

import asyncio
import json
import logging
import os
from copy import deepcopy
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from time import monotonic
from typing import Any, Callable
from uuid import uuid4

from .brain import BrainExecutor, DeterministicEvaluator
from .campaign_feedback import (
    SMOOTHING_WINDOWS,
    cost_sensitive_region_note,
    direction_warning,
    grounded_catalog,
    refinement_parents,
    refinement_slots,
    result_rows,
    sign_flip_sharpe_threshold,
)
from .catalog import CatalogService
from .fastexpr import ExpressionValidationError, FastExprCompiler
from .llm import AgentModelConfig
from .models import (
    BrainConfig,
    CampaignPolicy,
    CampaignReport,
    CampaignStatus,
    AlphaCandidate,
    CompiledCandidate,
    EvaluationDecision,
    EvaluationThresholds,
    ExpressionNode,
    HypothesisSpec,
    ResearchCampaign,
    ResearchProposal,
    ResearchReport,
    ResearchRun,
    RunStatus,
    SimulationPolicy,
    STRUCTURAL_SETTING_FIELDS,
    TUNABLE_SETTING_FIELDS,
    settings_fingerprint,
    structural_settings_signature,
)
from .repository import ResearchRepository
from .operator_spec import describe_operator
from .progress import (
    LiveResearchProgressReporter,
    ResearchProgressNotifier,
)

logger = logging.getLogger(__name__)

POST_ACTION_REVIEW_PATH = (
    Path(__file__).resolve().parents[1] / "docs" / "POST_ACTION_REVIEW.md"
)

AUTONOMOUS_DISCOVERY_PROMPT = """
No user research idea has been supplied. Originate the research statement
yourself. Use the research lessons, area scorecards, prior-research memory,
setting evidence, and available catalog to select one underexplored but
economically plausible hypothesis for the configured BRAIN context.

Optimize for expected learning value, not novelty alone: balance economic
plausibility, data availability, historical viability, crowding risk, and the
cost of testing. Do not ask the user to choose a topic. Produce one complete,
falsifiable ResearchProposal and let the normal deterministic validation
pipeline decide whether its candidates are executable.
""".strip()

JSON_PROPOSAL_FINALIZATION_REQUEST = """
Finalize now without performing more research.
Return exactly one complete raw JSON object conforming to the ResearchProposal
schema in your instructions. Do not call any tool, use Markdown fences, explain
the response, or omit required fields. Keep narrative fields concise so the
entire object fits in the response. Omit hypothesis and candidate IDs so the
application can assign UUIDs.
""".strip()

JSON_PROPOSAL_CORRECTION_REQUEST = """
Correct the previous finalization, which was invalid or truncated. Rebuild it
from the research evidence and return exactly one complete, compact raw JSON
object. Do not call any tool, use Markdown fences, explain the response, or
omit required fields. Preserve the research conclusions and use the
ResearchProposal schema in your instructions.
""".strip()

CANDIDATE_DIVERSITY_INSTRUCTIONS = """
Candidate diversity and uniqueness rules:
- Candidate identity is the compiled FASTEXPR plus the complete simulation
  settings. Every such pair must be unique within the proposal.
- Use exactly one baseline candidate for each expression. That single baseline
  may anchor multiple declared one-setting alternatives; never repeat the
  baseline once per alternative.
- Different names, rationales, parent IDs, or variation labels do not make two
  otherwise identical candidates distinct.
- Prefer different economic measurements of the same hypothesis: alternative
  fields or datasets for the same concept, complementary constructions, or
  transformations that test materially different facets of the mechanism.
- Do not fill the budget with nearby lookbacks, cosmetic operator changes, or
  repeated ranks. Include at most one window-only robustness variant, and only
  when its horizon has an explicit economic rationale.
- Before submitting, self-audit the canonical expression tree and complete
  settings of every candidate and remove exact duplicates.
""".strip()

CAMPAIGN_REFINEMENT_INSTRUCTIONS = """
Campaign round rules (exploit and explore):
- Candidate identity is the compiled FASTEXPR plus the complete simulation
  settings. Every such pair must be unique within the round and must not
  repeat any previously simulated expression.
- The round has REFINE slots and EXPLORE slots; the user message states how
  many of each and names the refinement parents.
- REFINE slots improve a named parent in a targeted way that answers its
  diagnosis: smoothing (ts_decay_linear, ts_mean), a different lookback with
  an economic reason, ts_backfill for sparse data, rank/zscore/winsorize
  normalization, group_rank or group_neutralize by industry or subindustry,
  trade_when conditioning, or combining the parent with a second confirming
  field. Close variants of a strong parent are allowed here; that is how
  promising implementations are improved. Set parent_candidate_id to the
  parent and variation_type to refine_promising.
- EXPLORE slots test materially different measurements of the same thesis:
  another field, dataset, or construction. Use replace_failed_proxy or
  alternative_implementation.
- Each candidate's variation_rationale must name the weakness it targets.
- Use exactly one baseline candidate per expression. A one-setting
  alternative must reuse a baseline expression from this round.
""".strip()

DISCOVERY_INSTRUCTIONS = """
The application has already loaded the post-action lessons, account setting
options, area scorecards, and an initial semantic search of prior research into
your input. Do not call tools to reload that evidence. Apply the relevant
lessons and use the database results to identify prior overlap, evidence
strength, and potentially underexplored areas. Form exactly one falsifiable
economic hypothesis. Once
its likely research domain and mechanism are known, call
get_simulation_setting_bundle once for the strongest classification context.
Use its evidence together with the complete account setting contexts and
constraints to create an explicit SettingsRecommendation. Then use the catalog
tools in the selected simulation context to ground the hypothesis in exact
dataset IDs, field IDs, field types, and operator signatures. Never invent a
field, operator, or account setting. Retrieve fields before using them.

Classify the hypothesis before simulation using orthogonal controlled fields:
- asset_classes: equities
- research_domains: macro, fundamentals, valuation, earnings, estimates,
  news_sentiment, liquidity_flows, volatility, technical, corporate_actions,
  alternative_data, or multi_factor
- mechanisms: momentum, mean_reversion, surprise, information_diffusion,
  quality, carry, relative_value, risk_premium, seasonality, or event_driven
- catalysts: earnings_release, analyst_revision, macro_release,
  corporate_action, news_event, or none

Include a novelty_statement that names the closest retrieved research and
explains the material difference. If no history exists, say so explicitly.

Treat the supplied Configuration as the initial fallback, not a mandatory
baseline. Select the hypothesis-fit baseline yourself from the exact
account_setting_options: instrument_type/region/delay/universe must form one
listed context, and every setting must satisfy its listed choices and numeric
limits. Choose structural context based on where the hypothesis and required
data make economic sense; choose neutralization, decay, truncation,
pasteurization, nan_handling, and max_trade from comparable scorecard evidence
when it is strong enough. If evidence is insufficient, use a clear
mechanism-based rationale, prefer conservative values near the initial
configuration, and label the evidence "insufficient". Never claim that an
unsupported setting is historically superior. When catalog tools are called,
pass the selected instrument_type, region, universe, and delay so retrieved
fields match the recommendation.

""".lstrip()

# Extra candidates a campaign round plans beyond what it simulates, so one
# that fails compilation or duplicates an earlier expression does not leave a
# simulation slot empty. Unused spares are never simulated.
CAMPAIGN_SPARE_CANDIDATES = 1

# Placeholder until the first round supplies the campaign's hypothesis.
AUTONOMOUS_CAMPAIGN_IDEA = "Autonomous hypothesis discovery campaign"

PLANNING_EXHAUSTED_SENTINEL = "__ALPHA_PLANNING_EXHAUSTED__"
SIMULATION_SETTING_FIELDS = (
    *STRUCTURAL_SETTING_FIELDS,
    *TUNABLE_SETTING_FIELDS,
)


def _same_setting_value(left: Any, right: Any) -> bool:
    """Compare API setting values without confusing numbers and identifiers."""

    if isinstance(left, str) or isinstance(right, str):
        return str(left).strip().upper() == str(right).strip().upper()
    return left == right


def _validate_simulation_settings(
    settings: BrainConfig,
    account_options: dict[str, Any],
    *,
    fallback_config: BrainConfig,
) -> None:
    """Reject settings not exposed by the connected BRAIN account."""

    contexts = account_options.get("contexts") or []
    if contexts:
        context = next(
            (
                item
                for item in contexts
                if _same_setting_value(
                    item.get("instrument_type"),
                    settings.instrument_type,
                )
                and _same_setting_value(item.get("region"), settings.region)
                and _same_setting_value(item.get("delay"), settings.delay)
            ),
            None,
        )
        if context is None:
            raise ValueError(
                "unsupported account simulation context: "
                f"{settings.instrument_type}/{settings.region}/delay={settings.delay}"
            )
        universes = context.get("universes") or []
        if universes and not any(
            _same_setting_value(value, settings.universe)
            for value in universes
        ):
            raise ValueError(
                f"unsupported universe {settings.universe!r} for "
                f"{settings.instrument_type}/{settings.region}/delay={settings.delay}"
            )
        neutralizations = context.get("neutralizations") or []
        if neutralizations and not any(
            _same_setting_value(value, settings.neutralization)
            for value in neutralizations
        ):
            raise ValueError(
                f"unsupported neutralization {settings.neutralization!r} for "
                f"{settings.instrument_type}/{settings.region}/delay={settings.delay}"
            )
    elif structural_settings_signature(settings) != structural_settings_signature(
        fallback_config
    ):
        raise ValueError(
            "account setting contexts are unavailable; keep instrument type, "
            "region, universe, delay, test period, and unit handling aligned "
            "with the run configuration"
        )

    constraints = account_options.get("constraints") or {}
    for field_name in SIMULATION_SETTING_FIELDS:
        constraint = constraints.get(field_name) or {}
        value = getattr(settings, field_name)
        choices = constraint.get("choices") or []
        if choices and not any(
            _same_setting_value(choice, value) for choice in choices
        ):
            raise ValueError(
                f"unsupported account setting {field_name}={value!r}; "
                f"allowed values: {choices}"
            )
        if isinstance(value, (int, float)) and not isinstance(value, bool):
            minimum = constraint.get("minimum")
            maximum = constraint.get("maximum")
            if minimum is not None and value < float(minimum):
                raise ValueError(
                    f"{field_name}={value} is below the account minimum {minimum}"
                )
            if maximum is not None and value > float(maximum):
                raise ValueError(
                    f"{field_name}={value} exceeds the account maximum {maximum}"
                )


def _with_structural_settings(
    settings: BrainConfig,
    source: BrainConfig,
) -> BrainConfig:
    return settings.model_copy(
        update={
            field_name: getattr(source, field_name)
            for field_name in STRUCTURAL_SETTING_FIELDS
        }
    )


def _bounded_environment_integer(
    name: str,
    default: int,
    *,
    minimum: int = 1,
    maximum: int,
) -> int:
    raw_value = os.environ.get(name, "").strip()
    if not raw_value:
        return default
    try:
        value = int(raw_value)
    except ValueError as exc:
        raise ValueError(f"{name} must be an integer") from exc
    if not minimum <= value <= maximum:
        raise ValueError(
            f"{name} must be between {minimum} and {maximum}"
        )
    return value


@dataclass(frozen=True)
class PlannerLimits:
    """Bounded planning budgets loaded once for a proposal attempt."""

    max_turns: int = 30
    exploration_turns: int = 16
    finalization_attempts: int = 2
    timeout_seconds: int = 900
    max_dataset_searches: int = 4
    max_field_fetches: int = 4
    max_vector_searches: int = 3
    max_operator_searches: int = 3
    max_setting_scorecards: int = 3
    max_distinct_datasets: int = 3

    @classmethod
    def from_env(cls) -> "PlannerLimits":
        max_turns = _bounded_environment_integer(
            "ALPHA_AGENT_MAX_TURNS", 30, minimum=8, maximum=60
        )
        finalization_attempts = _bounded_environment_integer(
            "ALPHA_AGENT_FINALIZATION_ATTEMPTS",
            2,
            maximum=4,
        )
        exploration_turns = _bounded_environment_integer(
            "ALPHA_AGENT_EXPLORATION_TURNS",
            16,
            minimum=4,
            maximum=50,
        )
        if exploration_turns + finalization_attempts > max_turns:
            raise ValueError(
                "ALPHA_AGENT_EXPLORATION_TURNS plus "
                "ALPHA_AGENT_FINALIZATION_ATTEMPTS cannot exceed "
                "ALPHA_AGENT_MAX_TURNS"
            )
        return cls(
            max_turns=max_turns,
            exploration_turns=exploration_turns,
            finalization_attempts=finalization_attempts,
            timeout_seconds=_bounded_environment_integer(
                "ALPHA_AGENT_PLANNING_TIMEOUT_SECONDS",
                900,
                minimum=30,
                maximum=7200,
            ),
            max_dataset_searches=_bounded_environment_integer(
                "ALPHA_AGENT_MAX_DATASET_SEARCHES", 4, maximum=20
            ),
            max_field_fetches=_bounded_environment_integer(
                "ALPHA_AGENT_MAX_FIELD_FETCHES", 4, maximum=20
            ),
            max_vector_searches=_bounded_environment_integer(
                "ALPHA_AGENT_MAX_VECTOR_SEARCHES", 3, maximum=20
            ),
            max_operator_searches=_bounded_environment_integer(
                "ALPHA_AGENT_MAX_OPERATOR_SEARCHES", 3, maximum=20
            ),
            max_setting_scorecards=_bounded_environment_integer(
                "ALPHA_AGENT_MAX_SETTING_SCORECARDS", 3, maximum=20
            ),
            max_distinct_datasets=_bounded_environment_integer(
                "ALPHA_AGENT_MAX_DISTINCT_DATASETS", 3, maximum=10
            ),
        )


@dataclass
class PlanningEvidenceLedger:
    """Cache tool results and retain compact evidence for recovery."""

    calls: dict[str, int] = field(default_factory=dict)
    requests: dict[str, int] = field(default_factory=dict)
    cache_hits: int = 0
    exhausted_tools: set[str] = field(default_factory=set)
    distinct_datasets: set[str] = field(default_factory=set)
    entries: list[dict[str, Any]] = field(default_factory=list)
    cache: dict[str, str] = field(default_factory=dict)

    @staticmethod
    def _cache_key(tool_name: str, arguments: dict[str, Any]) -> str:
        normalized = json.dumps(
            arguments,
            sort_keys=True,
            separators=(",", ":"),
            default=str,
        ).lower()
        return f"{tool_name}:{normalized}"

    def request(
        self,
        tool_name: str,
        arguments: dict[str, Any],
        *,
        limit: int,
        loader: Callable[[], Any],
    ) -> str:
        self.requests[tool_name] = self.requests.get(tool_name, 0) + 1
        cache_key = self._cache_key(tool_name, arguments)
        if cache_key in self.cache:
            self.cache_hits += 1
            return self.cache[cache_key]
        used = self.calls.get(tool_name, 0)
        if used >= limit:
            self.exhausted_tools.add(tool_name)
            return json.dumps(
                {
                    "status": "budget_exhausted",
                    "tool": tool_name,
                    "limit": limit,
                    "instruction": (
                        "Use the evidence already collected and finalize the "
                        "proposal now."
                    ),
                }
            )
        self.calls[tool_name] = used + 1
        try:
            value = loader()
            rendered = (
                value
                if isinstance(value, str)
                else json.dumps(value, allow_nan=False, default=str)
            )
        except Exception as exc:
            rendered = json.dumps(
                {
                    "status": "error",
                    "tool": tool_name,
                    "error": str(exc),
                    "instruction": (
                        "Continue with other available evidence; do not repeat "
                        "the identical request."
                    ),
                }
            )
        self.cache[cache_key] = rendered
        self.entries.append(
            {
                "tool": tool_name,
                "arguments": arguments,
                "result": rendered[:8000],
            }
        )
        return rendered

    def dataset_field_request(
        self,
        dataset_id: str,
        arguments: dict[str, Any],
        *,
        limit: int,
        max_distinct_datasets: int,
        loader: Callable[[], Any],
    ) -> str:
        cache_key = self._cache_key("get_dataset_fields", arguments)
        if cache_key in self.cache:
            self.requests["get_dataset_fields"] = (
                self.requests.get("get_dataset_fields", 0) + 1
            )
            self.cache_hits += 1
            return self.cache[cache_key]
        if (
            dataset_id not in self.distinct_datasets
            and len(self.distinct_datasets) >= max_distinct_datasets
        ):
            self.requests["get_dataset_fields"] = (
                self.requests.get("get_dataset_fields", 0) + 1
            )
            self.exhausted_tools.add("get_dataset_fields")
            return json.dumps(
                {
                    "status": "budget_exhausted",
                    "tool": "get_dataset_fields",
                    "reason": "distinct_dataset_limit",
                    "limit": max_distinct_datasets,
                    "instruction": (
                        "Use fields from datasets already inspected and "
                        "finalize the proposal."
                    ),
                }
            )
        self.distinct_datasets.add(dataset_id)
        return self.request(
            "get_dataset_fields",
            arguments,
            limit=limit,
            loader=loader,
        )

    def render(self, *, max_characters: int = 60000) -> str:
        text = json.dumps(self.entries, allow_nan=False, default=str)
        if len(text) <= max_characters:
            return text
        return text[:max_characters] + (
            "\n[Evidence ledger truncated; use the retained entries.]"
        )

    def diagnostics(self) -> dict[str, Any]:
        return {
            "tool_calls": dict(sorted(self.calls.items())),
            "tool_requests": dict(sorted(self.requests.items())),
            "cache_hits": self.cache_hits,
            "unique_datasets": len(self.distinct_datasets),
            "budget_exhausted_tools": sorted(self.exhausted_tools),
        }


class PlanningExhaustedError(RuntimeError):
    """Planning could not produce a valid proposal within bounded resources."""

    def __init__(
        self,
        reason: str,
        *,
        diagnostics: dict[str, Any],
        evidence_context: str,
    ) -> None:
        self.reason = reason
        self.diagnostics = diagnostics
        self.evidence_context = evidence_context
        super().__init__(
            f"{reason}. Planner diagnostics: "
            + json.dumps(diagnostics, sort_keys=True)
        )


def _run_agent_with_timeout(
    runner: Any,
    agent: Any,
    *,
    input: Any,
    max_turns: int,
    run_config: Any,
    timeout_seconds: float,
    error_handlers: Any = None,
) -> Any:
    """Run the async SDK with a real wall-clock deadline from synchronous CLI."""

    async def execute() -> Any:
        return await asyncio.wait_for(
            runner.run(
                agent,
                input=input,
                max_turns=max_turns,
                run_config=run_config,
                error_handlers=error_handlers,
            ),
            timeout=timeout_seconds,
        )

    try:
        asyncio.get_running_loop()
    except RuntimeError:
        return asyncio.run(execute())
    raise RuntimeError(
        "synchronous planner cannot run inside an active asyncio event loop"
    )


def _planning_memory_query(idea: str | None) -> str:
    """Keep mandatory semantic retrieval focused and within embedding limits."""

    if not idea:
        return (
            "underexplored viable equity alpha research with measured outcomes"
        )
    marker = "\n\nRoot hypothesis:\n"
    if marker in idea:
        hypothesis_text = idea.split(marker, 1)[1].split(
            "\n\nBest candidate ID:", 1
        )[0]
        try:
            hypothesis = json.loads(hypothesis_text)
        except (json.JSONDecodeError, TypeError):
            hypothesis = None
        if isinstance(hypothesis, dict):
            terms = [
                hypothesis.get("title"),
                *(hypothesis.get("research_domains") or []),
                *(hypothesis.get("mechanisms") or []),
                *(hypothesis.get("data_concepts") or []),
            ]
            focused = " ".join(
                str(term).strip() for term in terms if str(term).strip()
            )
            if focused:
                return focused[:1000]
    return " ".join(idea.split())[:1000]


def load_post_action_review() -> str:
    """Load the fixed, non-secret lessons register used by the planner."""

    try:
        return POST_ACTION_REVIEW_PATH.read_text(encoding="utf-8")
    except OSError:
        return (
            "The post-action review is unavailable. Treat this as a planning "
            "warning and continue using research memory and area scorecards."
        )


def proposal_from_unstructured_output(value: Any) -> ResearchProposal | None:
    """Recover a typed proposal from JSON returned instead of a tool call."""

    if isinstance(value, ResearchProposal):
        return value

    payloads: list[Any] = []
    if isinstance(value, dict):
        payloads.append(value.get("proposal", value))
    elif isinstance(value, str):
        text = value.strip()
        if text.startswith("```") and text.endswith("```"):
            lines = text.splitlines()
            if len(lines) >= 3:
                text = "\n".join(lines[1:-1]).strip()

        decoder = json.JSONDecoder()
        payloads.append(text)
        for position, character in enumerate(text):
            if character != "{":
                continue
            try:
                decoded, _ = decoder.raw_decode(text[position:])
            except json.JSONDecodeError:
                continue
            payloads.append(decoded)

    for payload in payloads:
        decoded: Any = None
        try:
            if isinstance(payload, str):
                decoded = json.loads(payload)
            else:
                decoded = payload
            if isinstance(decoded, dict) and isinstance(
                decoded.get("proposal"), dict
            ):
                decoded = decoded["proposal"]
            return ResearchProposal.model_validate(decoded)
        except (json.JSONDecodeError, TypeError, ValueError):
            if not isinstance(decoded, dict):
                continue
            repaired = _repair_common_provider_deviations(decoded)
            try:
                return ResearchProposal.model_validate(repaired)
            except (TypeError, ValueError):
                continue
    return None


def _repair_common_provider_deviations(
    value: dict[str, Any],
) -> dict[str, Any]:
    """Conservatively repair common cross-field proposal inconsistencies.

    This fallback preserves the hypothesis and expression trees. If a
    provider's controlled-setting experiment is internally inconsistent, it
    converts candidates to the declared baseline instead of inventing a new
    alternative or expression.
    """

    payload = deepcopy(value)
    if isinstance(payload.get("proposal"), dict):
        payload = deepcopy(payload["proposal"])
    hypothesis = payload.get("hypothesis")
    candidates = payload.get("candidates")
    if not isinstance(hypothesis, dict) or not isinstance(candidates, list):
        return payload

    recommendation = hypothesis.get("settings_recommendation")
    if not isinstance(recommendation, dict):
        return payload
    baseline = recommendation.get("baseline")
    if not isinstance(baseline, dict):
        return payload

    recommendation["alternatives"] = []
    try:
        declared_budget = int(hypothesis.get("candidate_budget") or 1)
    except (TypeError, ValueError):
        declared_budget = 1
    hypothesis["candidate_budget"] = max(len(candidates), declared_budget)
    for candidate in candidates:
        if not isinstance(candidate, dict):
            continue
        candidate["settings"] = deepcopy(baseline)
        candidate["settings_role"] = "baseline"
        rationale = str(candidate.get("settings_rationale") or "").strip()
        if len(rationale) < 20:
            candidate["settings_rationale"] = (
                "Uses the declared baseline settings for a controlled test."
            )
    return payload


def _output_preview(value: Any, limit: int = 500) -> str:
    """Return a compact provider-output preview for local diagnostics."""

    if value is None:
        return "<empty>"
    text = value if isinstance(value, str) else repr(value)
    compact = " ".join(text.split())
    if len(compact) <= limit:
        return compact
    return compact[:limit] + "..."


def _proposal_output_diagnostic(value: Any) -> str:
    """Describe whether the last provider output was truncated or invalid."""

    if not isinstance(value, str):
        return f"output_type={type(value).__name__}"
    text = value.strip()
    if text.startswith("```") and text.endswith("```"):
        lines = text.splitlines()
        if len(lines) >= 3:
            text = "\n".join(lines[1:-1]).strip()
    try:
        decoded = json.loads(text)
    except json.JSONDecodeError as exc:
        tail = " ".join(text[-300:].split())
        return (
            f"output_length={len(text)}, invalid_json_at={exc.pos}, "
            f"reason={exc.msg}, output_tail={tail!r}"
        )
    try:
        ResearchProposal.model_validate(decoded)
    except (TypeError, ValueError) as exc:
        validation = " ".join(str(exc).split())
        return (
            f"output_length={len(text)}, json_complete=true, "
            f"validation={validation[:1200]}"
        )
    return f"output_length={len(text)}, json_complete=true"


def build_json_proposal_finalizer(
    model: Any,
    model_settings: Any = None,
    candidate_limit: int = 4,
) -> Any:
    """Build a tool-free finalizer for restricted compatible providers."""

    from agents import Agent, ModelSettings

    schema = json.dumps(
        ResearchProposal.model_json_schema(),
        separators=(",", ":"),
    )
    return Agent(
        name="Research Proposal Finalizer",
        instructions=(
            "The research and catalog work is already complete in the supplied "
            "conversation. Reconstruct the complete proposal from that evidence. "
            "Return exactly one JSON object conforming to the schema below. Do "
            "not use Markdown fences, explain, ask questions, or call tools. "
            "Omit hypothesis and candidate IDs so the application can assign "
            "UUIDs. Always include every required field and candidate. Keep "
            f"the candidate list to at most {max(1, candidate_limit)} items "
            "and set candidate_budget to at least the actual candidate count. "
            "economic_rationale under 600 characters; keep every other "
            "rationale, evidence summary, variation explanation, and "
            "falsification condition under 300 characters. Prefer compact "
            "sentences and never repeat the schema or research narrative. "
            "ResearchProposal JSON schema:\n"
            + schema
        ),
        model=model,
        model_settings=model_settings or ModelSettings(),
        tools=[],
        output_type=None,
    )


def constrain_planner_proposal(
    proposal: ResearchProposal,
    candidate_budget: int,
) -> ResearchProposal:
    """Enforce the code-owned candidate ceiling on provider output."""

    if len(proposal.candidates) <= candidate_budget:
        return proposal

    recommendation = proposal.hypothesis.settings_recommendation
    baseline_fingerprint = settings_fingerprint(recommendation.baseline)
    baseline_candidates = [
        candidate
        for candidate in proposal.candidates
        if (
            candidate.settings_role == "baseline"
            and settings_fingerprint(candidate.settings) == baseline_fingerprint
        )
    ]
    selected = baseline_candidates[:candidate_budget]
    selected_expressions = {
        candidate.expression.model_dump_json() for candidate in selected
    }

    declared_alternatives = {
        settings_fingerprint(settings): settings
        for settings in recommendation.alternatives
    }
    represented_alternatives: set[str] = set()
    for candidate in proposal.candidates:
        if len(selected) >= candidate_budget:
            break
        fingerprint = settings_fingerprint(candidate.settings)
        if (
            candidate.settings_role == "alternative"
            and fingerprint in declared_alternatives
            and candidate.expression.model_dump_json() in selected_expressions
            and fingerprint not in represented_alternatives
        ):
            selected.append(candidate)
            represented_alternatives.add(fingerprint)

    kept_alternatives = [
        settings
        for settings in recommendation.alternatives
        if settings_fingerprint(settings) in represented_alternatives
    ]
    constrained_recommendation = recommendation.model_copy(
        deep=True,
        update={"alternatives": kept_alternatives},
    )
    constrained_hypothesis = proposal.hypothesis.model_copy(
        deep=True,
        update={
            "candidate_budget": candidate_budget,
            "settings_recommendation": constrained_recommendation,
        },
    )
    return ResearchProposal(
        hypothesis=constrained_hypothesis,
        candidates=selected,
    )


def _fit_injected_candidates(
    proposal: ResearchProposal,
    injected: list[AlphaCandidate],
    batch_size: int,
) -> ResearchProposal:
    """Put deterministic candidates first and trim the planner's to fit.

    Settings alternatives are dropped before baselines, and a baseline is
    only dropped when no remaining alternative reuses its expression, so the
    controlled-settings rules still hold after trimming.
    """

    planned = list(proposal.candidates)
    room = max(0, batch_size - len(injected))
    while len(planned) > room:
        alternatives = [
            index
            for index, candidate in enumerate(planned)
            if candidate.settings_role == "alternative"
        ]
        if alternatives:
            planned.pop(alternatives[-1])
            continue
        planned.pop()
    candidates = [*injected, *planned]
    represented = {
        settings_fingerprint(candidate.settings)
        for candidate in candidates
        if candidate.settings_role == "alternative"
    }
    recommendation = proposal.hypothesis.settings_recommendation
    hypothesis = proposal.hypothesis.model_copy(
        deep=True,
        update={
            "settings_recommendation": recommendation.model_copy(
                deep=True,
                update={
                    "alternatives": [
                        settings
                        for settings in recommendation.alternatives
                        if settings_fingerprint(settings) in represented
                    ]
                },
            )
        },
    )
    return ResearchProposal(
        hypothesis=hypothesis,
        candidates=[
            candidate.model_copy(update={"hypothesis_id": hypothesis.id})
            for candidate in candidates
        ],
    )


def root_hypothesis_of(report: CampaignReport | None) -> HypothesisSpec | None:
    """The thesis fixed by the campaign's first planned round."""

    for item in report.rounds if report else []:
        if item.proposal is not None:
            return item.proposal.hypothesis.model_copy(deep=True)
    return None


def campaign_resume_policy(report: CampaignReport) -> CampaignPolicy:
    """The limits a campaign started with; resuming never widens them."""

    campaign = report.campaign
    values = {
        name: getattr(campaign, name)
        for name in (
            "batch_size",
            "max_rounds",
            "max_total_simulations",
            "stop_after_stalled_rounds",
            "confirmation_rounds",
        )
    }
    if report.minimum_score_improvement is not None:
        values["minimum_score_improvement"] = report.minimum_score_improvement
    return CampaignPolicy(**values)


def prepare_campaign_resume(report: CampaignReport) -> None:
    """Return a waiting or interrupted campaign to the start of its round."""

    campaign = report.campaign
    if campaign.status not in {CampaignStatus.ACTIVE, CampaignStatus.FAILED}:
        raise ValueError(
            f"campaign {campaign.id} already ended with status "
            f"{campaign.status}: {campaign.stop_reason}"
        )
    for item in [entry for entry in report.rounds if entry.partial]:
        if item.run.iteration_number != report.current_iteration or (
            campaign.rounds_completed >= report.current_iteration
        ):
            continue
        # The interrupted round runs again, so its expressions must not count
        # as already tested.
        report.rounds.remove(item)
        report.planning_failures.append(
            {
                "iteration": report.current_iteration,
                "status": "ROUND_INTERRUPTED",
                "error": item.run.error or "the round did not finish",
            }
        )
    if campaign.rounds_completed >= report.current_iteration:
        # Stopped after a round was recorded but before the next one began.
        report.current_iteration = campaign.rounds_completed + 1
    campaign.simulations_used += report.reserved_simulations
    report.reserved_simulations = 0
    report.waiting_for_round = False
    report.partial = False
    report.failure_phase = None
    report.error_type = None
    campaign.status = CampaignStatus.ACTIVE
    campaign.error = None
    campaign.stop_reason = None


def _finite_metric(metrics: dict[str, Any], name: str) -> float:
    try:
        value = float(metrics.get(name, 0.0))
    except (TypeError, ValueError):
        return 0.0
    if value != value or abs(value) == float("inf"):
        return 0.0
    return value


def campaign_candidate_score(decision: EvaluationDecision) -> float:
    """Rank campaign candidates without replacing deterministic acceptance."""

    metrics = decision.metrics
    return (
        (1000.0 if decision.accepted else 0.0)
        + 10.0 * _finite_metric(metrics, "sharpe")
        + 5.0 * _finite_metric(metrics, "fitness")
        + _finite_metric(metrics, "returns")
        - _finite_metric(metrics, "drawdown")
    )


class AlphaResearchPlanner:
    """One manager agent with narrow, read-only research and catalog tools."""

    def __init__(
        self,
        catalog: CatalogService,
        repository: ResearchRepository,
        *,
        config: BrainConfig,
        model: str | None = None,
        candidate_budget: int = 8,
        locked_context_fields: tuple[str, ...] = (),
    ) -> None:
        self.catalog = catalog
        self.repository = repository
        self.config = config
        self.locked_context_fields = tuple(locked_context_fields)
        self.model = (
            model
            or os.environ.get("ALPHA_AGENT_MODEL")
            or os.environ.get("OPENAI_MODEL")
            or "gpt-5-mini"
        )
        self.candidate_budget = candidate_budget
        self.last_diagnostics: dict[str, Any] = {}

    def plan(
        self,
        idea: str | None = None,
        *,
        recovery_evidence: str | None = None,
        campaign_round: bool = False,
    ) -> ResearchProposal:
        """Plan one proposal.

        ``campaign_round`` marks a later campaign round. The thesis,
        classification and structural context are already fixed by code and
        the earlier rounds' grounded catalog is in ``idea``, so the planner
        skips hypothesis discovery and spends its budget on implementations.
        """

        from agents import Agent, RunConfig, Runner, function_tool

        autonomous = idea is None
        campaign_round = campaign_round and not autonomous
        provider = AgentModelConfig.from_env(self.model)
        limits = PlannerLimits.from_env()
        started_at = monotonic()
        deadline = started_at + limits.timeout_seconds
        catalog = self.catalog
        repository = self.repository
        config = self.config
        submitted_proposals: list[ResearchProposal] = []
        ledger = PlanningEvidenceLedger()
        max_turns_exceeded = False
        finalization_attempts = 0

        def remaining_seconds() -> float:
            return max(0.0, deadline - monotonic())

        lessons = ledger.request(
            "read_research_lessons",
            {},
            limit=1,
            loader=load_post_action_review,
        )
        account_settings_error: str | None = None
        try:
            live_account_options = catalog.get_setting_options(config)
        except Exception as exc:
            live_account_options = {}
            account_settings_error = str(exc)
            logger.warning(
                "Could not preload BRAIN simulation setting options: %s",
                exc,
            )
        account_settings = ledger.request(
            "get_account_setting_options",
            {},
            limit=1,
            loader=lambda: (
                {
                    "status": "available",
                    "initial_settings": config.model_dump(mode="json"),
                    **live_account_options,
                }
                if live_account_options
                else {
                    "status": "unavailable_offline",
                    "initial_settings": config.model_dump(mode="json"),
                    "error": account_settings_error,
                }
            ),
        )
        area_scorecards = {} if campaign_round else {
            dimension: ledger.request(
                "get_research_area_scorecards",
                {"dimension": dimension, "limit": 20},
                limit=3,
                loader=lambda dimension=dimension: (
                    repository.get_research_area_scorecards(
                        dimension=dimension,
                        region=config.region,
                        limit=20,
                    )
                ),
            )
            for dimension in ("research_domain", "mechanism", "catalyst")
        }
        prior_research_query = _planning_memory_query(idea)
        prior_research = "skipped: campaign refinement round" if campaign_round else ledger.request(
            "search_prior_research",
            {"query": prior_research_query, "limit": 10},
            limit=limits.max_vector_searches,
            loader=lambda: repository.search_research_memory(
                prior_research_query,
                config=config,
                limit=10,
            ),
        )
        preloaded_evidence = json.dumps(
            {
                "post_action_lessons": lessons,
                "account_setting_options": account_settings,
                "area_scorecards": area_scorecards,
                "closest_prior_research": prior_research,
            },
            allow_nan=False,
        )

        def planning_config(
            instrument_type: str | None,
            region: str | None,
            universe: str | None,
            delay: int | None,
        ) -> BrainConfig:
            selected = config.model_copy(
                update={
                    key: value
                    for key, value in {
                        "instrument_type": instrument_type,
                        "region": region,
                        "universe": universe,
                        "delay": delay,
                    }.items()
                    if value is not None
                }
            )
            _validate_simulation_settings(
                selected,
                live_account_options,
                fallback_config=config,
            )
            return selected

        @function_tool
        def search_datasets(
            query: str,
            limit: int = 10,
            instrument_type: str | None = None,
            region: str | None = None,
            universe: str | None = None,
            delay: int | None = None,
        ) -> str:
            """Search datasets in an account-allowed simulation context."""

            bounded_limit = min(max(limit, 1), 20)
            selected_config = planning_config(
                instrument_type,
                region,
                universe,
                delay,
            )
            return ledger.request(
                "search_datasets",
                {
                    "query": query,
                    "limit": bounded_limit,
                    "context": selected_config.model_dump(mode="json"),
                },
                limit=limits.max_dataset_searches,
                loader=lambda: [
                    record.model_dump(mode="json")
                    for record in catalog.search_datasets(
                        query,
                        config=selected_config,
                        limit=bounded_limit,
                    )
                ],
            )

        @function_tool
        def get_dataset_fields(
            dataset_id: str,
            query: str,
            limit: int = 30,
            instrument_type: str | None = None,
            region: str | None = None,
            universe: str | None = None,
            delay: int | None = None,
        ) -> str:
            """Fetch/search fields in an account-allowed simulation context."""

            bounded_limit = min(max(limit, 1), 20)
            selected_config = planning_config(
                instrument_type,
                region,
                universe,
                delay,
            )

            def load_fields() -> list[dict[str, Any]]:
                catalog.ensure_dataset_fields(dataset_id, selected_config)
                return [
                    record.model_dump(mode="json")
                    for record in catalog.search_fields(
                        query,
                        config=selected_config,
                        dataset_ids=[dataset_id],
                        limit=bounded_limit,
                    )
                ]

            return ledger.dataset_field_request(
                dataset_id,
                {
                    "dataset_id": dataset_id,
                    "query": query,
                    "limit": bounded_limit,
                    "context": selected_config.model_dump(mode="json"),
                },
                limit=limits.max_field_fetches,
                max_distinct_datasets=limits.max_distinct_datasets,
                loader=load_fields,
            )

        @function_tool
        def search_operators(
            query: str,
            categories: list[str],
            limit: int = 20,
        ) -> str:
            """Search exact account-enabled REGULAR FASTEXPR operators.

            ``signature`` gives the kind of every input and of the output.
            """

            bounded_limit = min(max(limit, 1), 40)
            normalized_categories = sorted(set(categories or []))
            return ledger.request(
                "search_operators",
                {
                    "query": query,
                    "categories": normalized_categories,
                    "limit": bounded_limit,
                },
                limit=limits.max_operator_searches,
                loader=lambda: [
                    describe_operator(record)
                    for record in catalog.search_operators(
                        query,
                        scope="REGULAR",
                        categories=normalized_categories or None,
                        limit=bounded_limit,
                    )
                ],
            )

        @function_tool
        def search_prior_research(query: str, limit: int = 10) -> str:
            """Search prior hypotheses and outcomes by meaning and keywords."""

            bounded_limit = min(max(limit, 1), 20)
            return ledger.request(
                "search_prior_research",
                {"query": query, "limit": bounded_limit},
                limit=limits.max_vector_searches,
                loader=lambda: repository.search_research_memory(
                    query,
                    config=config,
                    limit=bounded_limit,
                ),
            )

        @function_tool
        def get_simulation_setting_scorecards(
            context_dimension: str,
            context_term: str,
            setting_dimension: str = "neutralization",
            region: str | None = None,
            limit: int = 30,
        ) -> str:
            """Compare setting evidence within a research domain or mechanism."""

            bounded_limit = min(max(limit, 1), 50)
            selected_region = region or config.region
            return ledger.request(
                "get_simulation_setting_scorecards",
                {
                    "context_dimension": context_dimension,
                    "context_term": context_term,
                    "setting_dimension": setting_dimension,
                    "region": selected_region,
                    "limit": bounded_limit,
                },
                limit=limits.max_setting_scorecards,
                loader=lambda: repository.get_simulation_setting_scorecards(
                    context_dimension=context_dimension,
                    context_term=context_term,
                    setting_dimension=setting_dimension or None,
                    region=selected_region,
                    limit=bounded_limit,
                ),
            )

        @function_tool
        def get_simulation_setting_bundle(
            context_dimension: str,
            context_term: str,
            region: str | None = None,
            limit: int = 30,
        ) -> str:
            """Get evidence for every tunable setting in one bounded request."""

            bounded_limit = min(max(limit, 1), 50)
            selected_region = region or config.region
            dimensions = list(TUNABLE_SETTING_FIELDS)
            return ledger.request(
                "get_simulation_setting_bundle",
                {
                    "context_dimension": context_dimension,
                    "context_term": context_term,
                    "region": selected_region,
                    "limit": bounded_limit,
                },
                limit=limits.max_setting_scorecards,
                loader=lambda: {
                    dimension: repository.get_simulation_setting_scorecards(
                        context_dimension=context_dimension,
                        context_term=context_term,
                        setting_dimension=dimension,
                        region=selected_region,
                        limit=bounded_limit,
                    )
                    for dimension in dimensions
                },
            )

        @function_tool
        def submit_research_proposal(proposal: ResearchProposal) -> str:
            """Submit the final validated research proposal exactly once."""

            submitted_proposals.append(proposal)
            return "Research proposal accepted."

        if autonomous:
            research_origin_instructions = """
No research idea was supplied by a user. You own research-statement discovery.
First inspect the post-action lessons and account setting options. Review area
scorecards across research_domain, mechanism, and catalyst to identify viable
areas, sparse areas, and overcrowded areas. Select a promising economic
mechanism, then search prior research for that concept and its closest
alternatives before committing to a hypothesis. If scorecard evidence is
sparse, prefer a clear economic mechanism that can be grounded in the
available catalog; never mistake absence of evidence for proof of opportunity.
Do not ask the user for a topic. The hypothesis title must be a standalone
research statement that clearly states the proposed effect.
""".strip()
        elif campaign_round:
            research_origin_instructions = """
This is a later round of an existing campaign. The economic thesis,
direction, taxonomy, horizon, falsification conditions, and structural
simulation context are fixed by code and will overwrite whatever you return
for them, so copy them from the root hypothesis in the user message. Do not
search prior research, review scorecards, or call
get_simulation_setting_bundle. The user message lists the datasets, fields,
and operators that already compiled in this campaign: use them directly.
Call catalog tools only when a specific new field or operator is needed for a
candidate. Spend the effort on better implementations.
""".strip()
        else:
            research_origin_instructions = """
A user supplied the starting research idea. Preserve its economic intent while
turning it into a precise, falsifiable hypothesis. Search prior research for
the core idea and review research_domain scorecards before committing to the
hypothesis.
""".strip()

        if campaign_round:
            discovery_instructions = """
Use the best refinement parent's settings as the SettingsRecommendation
baseline unless its diagnosis points at a setting, and keep the evidence
label honest. Retrieve fields before using any field that is not already
listed as grounded. Never invent a field, operator, or account setting.

""".lstrip()
            diversity_instructions = CAMPAIGN_REFINEMENT_INSTRUCTIONS
        else:
            discovery_instructions = DISCOVERY_INSTRUCTIONS
            diversity_instructions = CANDIDATE_DIVERSITY_INSTRUCTIONS

        if self.locked_context_fields:
            locked = ", ".join(
                f"{name}={getattr(config, name)}"
                for name in self.locked_context_fields
            )
            discovery_instructions = (
                "The user fixed these simulation settings: "
                f"{locked}. Do not change them in any candidate, baseline, "
                "or alternative, and pass them to every catalog tool call. "
                "Choose the remaining structural settings (such as the "
                "universe) only from contexts the account lists for them.\n\n"
                + discovery_instructions
            )

        instructions = f"""
You are the manager for a hypothesis-first WorldQuant BRAIN alpha research run.
Configuration: {config.model_dump_json()}.
Maximum candidates: {self.candidate_budget}.

{research_origin_instructions}

{discovery_instructions}The SettingsRecommendation must contain a baseline, evidence label, evidence
summary, and rationale. It may declare at most two controlled alternatives.
Each alternative must change exactly one tunable setting. For every alternative
candidate, the proposal must contain a baseline candidate with the identical
expression so the setting effect is identifiable. Reuse one baseline candidate
when multiple alternatives test that expression; never duplicate that baseline.
Set settings_role and settings_rationale on every candidate. Do not create a
settings sweep.

{diversity_instructions}

Return a ResearchProposal. Build every expression as an ExpressionNode tree:
- field: {{"kind":"field","field_id":"exact_id"}}
- literal: {{"kind":"literal","literal":20}}
- operator:
  {{"kind":"operator","operator":"ts_mean","arguments":[...]}}

VECTOR fields must first be wrapped by an available vec_* operator. Use only
REGULAR-scope operators returned by search_operators. MATRIX fields are already
scalar matrices and must not be wrapped in vec_* operators. Follow each
operator's signature exactly: give arguments in its order, whole numbers for
window, a group (never a number) for group, and constants for number, flag and
text options. To set a later option, also give the ones before it. Check every
retrieved field's exact type before building its expression. Prefer
economically distinct candidates rather than parameter sweeps. Keep expression
depth modest. Each candidate must explain its rationale. Leave hypothesis_id
blank on candidates; code will link it. Omit hypothesis and candidate ID fields
so code can assign UUIDs; never invent placeholder IDs such as hyp-001. Include
explicit falsification conditions.
There is no alpha-submission tool and passing candidates still require human
review.

Exploration is strictly bounded. Inspect no more than three datasets and stop
searching as soon as enough exact fields and operators exist for the candidate
budget. Never repeat an equivalent tool request. If any tool returns
budget_exhausted, use the evidence already collected and immediately call
submit_research_proposal with a partial but valid proposal.
""".strip()

        tools = [
            search_prior_research,
            get_simulation_setting_scorecards,
            get_simulation_setting_bundle,
            search_datasets,
            get_dataset_fields,
            search_operators,
            submit_research_proposal,
        ]
        instructions += (
            "\n\nAfter all research and catalog calls are complete, call "
            "submit_research_proposal exactly once with the complete final "
            "ResearchProposal. Do not return the proposal as plain text."
        )

        agent = Agent(
            name="Alpha Research Manager",
            instructions=instructions,
            model=provider.build_model(),
            model_settings=provider.build_model_settings(),
            tools=tools,
            output_type=None,
            tool_use_behavior={
                "stop_at_tool_names": ["submit_research_proposal"]
            },
        )
        planning_input = (
            idea or AUTONOMOUS_DISCOVERY_PROMPT
        ) + (
            "\n\nApplication-preloaded planning evidence:\n"
            + preloaded_evidence
        )
        if recovery_evidence:
            planning_input += (
                "\n\nEvidence recovered from a previous bounded planning "
                "attempt. Reuse it instead of repeating searches:\n"
                + recovery_evidence[:60000]
            )

        def handle_max_turns(handler_input: Any) -> dict[str, Any]:
            nonlocal max_turns_exceeded
            max_turns_exceeded = True
            return {
                "final_output": PLANNING_EXHAUSTED_SENTINEL,
                "include_in_history": False,
            }

        run_config = RunConfig(
            tracing_disabled=not provider.tracing_enabled,
        )
        result = None
        timed_out = False
        try:
            result = _run_agent_with_timeout(
                Runner,
                agent,
                input=planning_input,
                max_turns=limits.exploration_turns,
                run_config=run_config,
                timeout_seconds=remaining_seconds(),
                error_handlers={"max_turns": handle_max_turns},
            )
        except TimeoutError:
            timed_out = True

        if submitted_proposals:
            self.last_diagnostics = {
                **ledger.diagnostics(),
                "turns_used": getattr(result, "_current_turn", None),
                "max_turns_exceeded": max_turns_exceeded,
                "timed_out": timed_out,
                "finalization_attempts": finalization_attempts,
                "elapsed_seconds": round(monotonic() - started_at, 3),
            }
            return submitted_proposals[-1]

        if result is not None:
            recovered = proposal_from_unstructured_output(result.final_output)
            if recovered is not None:
                self.last_diagnostics = {
                    **ledger.diagnostics(),
                    "turns_used": getattr(result, "_current_turn", None),
                    "max_turns_exceeded": max_turns_exceeded,
                    "timed_out": timed_out,
                    "finalization_attempts": finalization_attempts,
                    "elapsed_seconds": round(monotonic() - started_at, 3),
                }
                return recovered

        if result is not None:
            recovery_input = result.to_input_list()
        else:
            recovery_input = [
                {
                    "role": "user",
                    "content": (
                        planning_input
                        + "\n\nPlanning evidence ledger:\n"
                        + ledger.render()
                    ),
                }
            ]
        finalizer = build_json_proposal_finalizer(
            agent.model,
            provider.build_finalizer_model_settings(),
            candidate_limit=self.candidate_budget,
        )
        last_finalizer_output: Any = None
        for attempt in range(limits.finalization_attempts):
            remaining = remaining_seconds()
            if remaining <= 0:
                timed_out = True
                break
            request = (
                JSON_PROPOSAL_FINALIZATION_REQUEST
                if attempt == 0
                else JSON_PROPOSAL_CORRECTION_REQUEST
            )
            finalization_input = list(recovery_input)
            finalization_input.append(
                {"role": "user", "content": request}
            )
            try:
                finalization_result = _run_agent_with_timeout(
                    Runner,
                    finalizer,
                    input=finalization_input,
                    max_turns=1,
                    run_config=run_config,
                    timeout_seconds=remaining,
                )
            except TimeoutError:
                timed_out = True
                break
            finalization_attempts += 1
            last_finalizer_output = finalization_result.final_output
            recovered = proposal_from_unstructured_output(
                last_finalizer_output
            )
            if recovered is not None:
                self.last_diagnostics = {
                    **ledger.diagnostics(),
                    "turns_used": getattr(result, "_current_turn", None),
                    "max_turns_exceeded": max_turns_exceeded,
                    "timed_out": timed_out,
                    "finalization_attempts": finalization_attempts,
                    "elapsed_seconds": round(monotonic() - started_at, 3),
                }
                return recovered

        self.last_diagnostics = {
            **ledger.diagnostics(),
            "turns_used": getattr(result, "_current_turn", None),
            "max_turns_exceeded": max_turns_exceeded,
            "timed_out": timed_out,
            "finalization_attempts": finalization_attempts,
            "elapsed_seconds": round(monotonic() - started_at, 3),
        }
        reason = (
            "planning timed out before a valid ResearchProposal was finalized"
            if timed_out
            else (
                "planning turn budget was exhausted and recovery did not "
                "produce a valid ResearchProposal"
                if max_turns_exceeded
                else (
                    "model provider did not submit or return valid "
                    "ResearchProposal JSON after bounded finalization"
                )
            )
        )
        if last_finalizer_output is not None:
            reason += (
                ". Last provider output: "
                + _output_preview(last_finalizer_output)
                + ". Diagnostic: "
                + _proposal_output_diagnostic(last_finalizer_output)
            )
        raise PlanningExhaustedError(
            reason,
            diagnostics=self.last_diagnostics,
            evidence_context=ledger.render(),
        )

    def plan_autonomously(self) -> ResearchProposal:
        """Originate a research statement without a user-supplied idea."""

        return self.plan(None)


class AlphaResearchOrchestrator:
    """Deterministic state machine around planning, compilation, and simulation."""

    def __init__(
        self,
        *,
        catalog: CatalogService,
        repository: ResearchRepository,
        config: BrainConfig | None = None,
        policy: SimulationPolicy | None = None,
        model: str | None = None,
        progress_notifier: ResearchProgressNotifier | None = None,
        live_progress: LiveResearchProgressReporter | None = None,
        locked_context_fields: tuple[str, ...] = (),
    ) -> None:
        self.catalog = catalog
        self.repository = repository
        self.config = config or BrainConfig()
        self.policy = policy or SimulationPolicy.from_env()
        self.model = model
        # Structural settings the user chose explicitly (for example
        # --region CHN). The planner may not change them.
        self.locked_context_fields = tuple(
            name for name in locked_context_fields
            if name in STRUCTURAL_SETTING_FIELDS
        )
        self.progress_notifier = (
            progress_notifier
            if progress_notifier is not None
            else ResearchProgressNotifier.from_env(repository)
        )
        self.live_progress = (
            live_progress
            if live_progress is not None
            else LiveResearchProgressReporter.from_env()
        )
        self.last_report: ResearchReport | None = None
        self.last_campaign_report: CampaignReport | None = None

    def plan_and_run(
        self,
        idea: str,
        *,
        simulate: bool = False,
    ) -> ResearchReport:
        self.last_report = None
        owns_progress = not self.live_progress.active
        if owns_progress:
            self.live_progress.start(
                idea,
                detail="Creating and grounding the hypothesis",
            )
        planner: AlphaResearchPlanner | None = None
        try:
            planner = AlphaResearchPlanner(
                self.catalog,
                self.repository,
                config=self.config,
                locked_context_fields=self.locked_context_fields,
                model=self.model,
                candidate_budget=self.policy.max_candidates_per_run,
            )
            proposal = constrain_planner_proposal(
                planner.plan(idea),
                self.policy.max_candidates_per_run,
            )
            self.live_progress.update(
                phase="grounding",
                detail=(
                    f"Hypothesis created with "
                    f"{len(proposal.candidates)} candidates"
                ),
                candidates_total=len(proposal.candidates),
            )
            report = self.execute_proposal(
                idea,
                proposal,
                simulate=simulate,
            )
            if planner.last_diagnostics:
                report.planning_diagnostics = planner.last_diagnostics
                self.repository.save_event(
                    report.run.id,
                    "planner.completed",
                    planner.last_diagnostics,
                )
            if owns_progress:
                self.live_progress.complete(
                    self._completion_detail(report)
                )
            return report
        except Exception as exc:
            if self.last_report is None:
                self.last_report = self._failed_planning_report(
                    idea,
                    exc,
                    planner=planner,
                )
            if owns_progress:
                self.live_progress.fail(str(exc))
            raise

    def discover_and_run(self, *, simulate: bool = False) -> ResearchReport:
        """Let the planner originate the hypothesis and use it as the run idea."""

        self.last_report = None
        owns_progress = not self.live_progress.active
        if owns_progress:
            self.live_progress.start(
                "Autonomous hypothesis discovery",
                detail="Selecting and grounding a research hypothesis",
            )
        planner: AlphaResearchPlanner | None = None
        try:
            planner = AlphaResearchPlanner(
                self.catalog,
                self.repository,
                config=self.config,
                locked_context_fields=self.locked_context_fields,
                model=self.model,
                candidate_budget=self.policy.max_candidates_per_run,
            )
            proposal = constrain_planner_proposal(
                planner.plan_autonomously(),
                self.policy.max_candidates_per_run,
            )
            research_statement = proposal.hypothesis.title
            self.live_progress.update(
                phase="grounding",
                detail=(
                    f"Hypothesis created with "
                    f"{len(proposal.candidates)} candidates"
                ),
                candidates_total=len(proposal.candidates),
            )
            report = self.execute_proposal(
                research_statement,
                proposal,
                simulate=simulate,
            )
            if planner.last_diagnostics:
                report.planning_diagnostics = planner.last_diagnostics
                self.repository.save_event(
                    report.run.id,
                    "planner.completed",
                    planner.last_diagnostics,
                )
            if owns_progress:
                self.live_progress.complete(
                    self._completion_detail(report)
                )
            return report
        except Exception as exc:
            if self.last_report is None:
                self.last_report = self._failed_planning_report(
                    "Autonomous hypothesis discovery",
                    exc,
                    planner=planner,
                )
            if owns_progress:
                self.live_progress.fail(str(exc))
            raise

    def run_campaign(
        self,
        idea: str | None,
        *,
        simulate: bool = True,
        campaign_policy: CampaignPolicy | None = None,
        planner_mode: str = "auto",
        written_round: ResearchProposal | None = None,
        resume: CampaignReport | None = None,
        checkpoint: Callable[[CampaignReport], None] | None = None,
    ) -> CampaignReport:
        """Iteratively test controlled implementations of one hypothesis.

        When ``idea`` is ``None``, the planner discovers the root hypothesis
        autonomously before the normal campaign refinement loop begins.

        With ``planner_mode="handoff"`` no model is called: ``written_round``
        is simulated as the current round, and the campaign returns with
        ``waiting_for_round`` set when it needs the next one. ``resume``
        continues a waiting or interrupted campaign in either mode, and
        ``checkpoint`` is called whenever its saved state should be updated.
        """

        self.last_report = None
        self.last_campaign_report = None
        if not simulate:
            raise ValueError(
                "campaigns require --simulate because later rounds depend "
                "on measured BRAIN outcomes"
            )
        handoff = planner_mode == "handoff"
        if resume is None:
            if idea is None and written_round is not None:
                idea = written_round.hypothesis.title
            policy = campaign_policy or CampaignPolicy(
                batch_size=self.policy.max_candidates_per_run
            )
            campaign = ResearchCampaign(
                idea=idea or AUTONOMOUS_CAMPAIGN_IDEA,
                model=self.model,
                batch_size=policy.batch_size,
                max_rounds=policy.max_rounds,
                max_total_simulations=policy.max_total_simulations,
                stop_after_stalled_rounds=policy.stop_after_stalled_rounds,
                confirmation_rounds=policy.confirmation_rounds,
            )
            self.repository.create_campaign(campaign)
            campaign_report = CampaignReport(
                campaign=campaign,
                minimum_score_improvement=policy.minimum_score_improvement,
                config=self.config,
                locked_context_fields=list(self.locked_context_fields),
            )
        else:
            campaign_report = resume
            campaign = resume.campaign
            policy = campaign_resume_policy(resume)
            prepare_campaign_resume(resume)
        campaign_report.planner = "handoff" if handoff else "auto"
        campaign_idea = campaign.idea
        save_checkpoint = checkpoint or (lambda _report: None)
        self.last_campaign_report = campaign_report
        root_hypothesis = root_hypothesis_of(campaign_report)
        first_iteration = max(1, campaign_report.current_iteration)
        autonomous = campaign_idea == AUTONOMOUS_CAMPAIGN_IDEA
        owns_progress = not self.live_progress.active
        if owns_progress:
            self.live_progress.start(
                campaign_idea,
                run_id=campaign.id,
                detail=(
                    (
                        "Discovering campaign hypothesis; up to "
                        if autonomous
                        else "Creating campaign hypothesis; up to "
                    )
                    + f"{policy.max_rounds} rounds"
                ),
            )
        seen_expression_hashes = {
            item.expression_hash
            for report in campaign_report.rounds
            for item in report.compiled
        }
        campaign_candidate_ids = {
            item.candidate.id
            for report in campaign_report.rounds
            for item in report.compiled
        }
        best_candidate_id = campaign.best_candidate_id
        best_score = campaign.best_score
        accepted_round = next(
            (
                report.run.iteration_number
                for report in campaign_report.rounds
                if any(item.accepted for item in report.evaluations)
            ),
            None,
        )

        try:
            for iteration in range(first_iteration, policy.max_rounds + 1):
                remaining = (
                    policy.max_total_simulations - campaign.simulations_used
                )
                if remaining <= 0:
                    campaign.status = CampaignStatus.BUDGET_EXHAUSTED
                    campaign.stop_reason = "total simulation budget exhausted"
                    break
                campaign_report.current_iteration = iteration
                batch_size = min(policy.batch_size, remaining)
                if handoff and written_round is None:
                    campaign_report.waiting_for_round = True
                    self._touch_campaign(campaign)
                    save_checkpoint(campaign_report)
                    if owns_progress:
                        self.live_progress.complete(
                            f"Campaign is waiting for round {iteration} to be "
                            f"written; {campaign.simulations_used} simulations "
                            "used so far"
                        )
                    return campaign_report
                if handoff and len(written_round.candidates) > batch_size:
                    raise ValueError(
                        f"the written round has {len(written_round.candidates)} "
                        f"candidates; round {iteration} allows {batch_size}"
                    )
                # A written round runs exactly as reviewed: no spare
                # candidates and no automatic sign flips or smoothing.
                spare = 0 if handoff else CAMPAIGN_SPARE_CANDIDATES
                self.live_progress.update(
                    phase="planning",
                    detail=(
                        f"Planning campaign round {iteration} / "
                        f"{policy.max_rounds}"
                    ),
                    run_id=campaign.id,
                    candidates_total=batch_size,
                    candidates_completed=0,
                    simulations_total=batch_size,
                    simulations_completed=0,
                    statistics_completed=0,
                    evaluations_completed=0,
                    alphas_generated=0,
                    accepted=0,
                )
                if handoff:
                    planned_proposal = written_round
                    written_round = None
                    planning_diagnostics: dict[str, Any] = {
                        "planner": "handoff",
                        "author": self.model,
                    }
                else:
                    planner = AlphaResearchPlanner(
                        self.catalog,
                        self.repository,
                        config=self.config,
                        locked_context_fields=self.locked_context_fields,
                        model=self.model,
                        candidate_budget=batch_size + spare,
                    )
                    planning_input = (
                        campaign_idea
                        if iteration == 1
                        else self._campaign_iteration_prompt(
                            campaign_report,
                            root_hypothesis,
                            batch_size=batch_size,
                            spare_candidates=spare,
                            best_candidate_id=best_candidate_id,
                            seen_expression_hashes=seen_expression_hashes,
                        )
                    )
                    planning_diagnostics = {}
                    try:
                        if iteration == 1 and autonomous:
                            planned_proposal = planner.plan_autonomously()
                        elif iteration == 1:
                            planned_proposal = planner.plan(planning_input)
                        else:
                            planned_proposal = planner.plan(
                                planning_input,
                                campaign_round=True,
                            )
                        planning_diagnostics = planner.last_diagnostics
                    except PlanningExhaustedError as first_error:
                        retry_batch_size = min(
                            batch_size,
                            max(2, batch_size // 2),
                        )
                        self.live_progress.update(
                            phase="planning_recovery",
                            detail=(
                                f"Round {iteration} planning exhausted; retrying "
                                f"once with {retry_batch_size} candidates"
                            ),
                            candidates_total=retry_batch_size,
                            simulations_total=retry_batch_size,
                        )
                        retry_planner = AlphaResearchPlanner(
                            self.catalog,
                            self.repository,
                            config=self.config,
                            locked_context_fields=self.locked_context_fields,
                            model=self.model,
                            candidate_budget=retry_batch_size + spare,
                        )
                        try:
                            planned_proposal = retry_planner.plan(
                                None if iteration == 1 and autonomous else planning_input,
                                recovery_evidence=first_error.evidence_context,
                                campaign_round=iteration > 1,
                            )
                            batch_size = retry_batch_size
                            planning_diagnostics = retry_planner.last_diagnostics
                        except PlanningExhaustedError as retry_error:
                            failure = {
                                "iteration": iteration,
                                "status": "PLANNING_EXHAUSTED",
                                "initial_candidate_budget": batch_size,
                                "retry_candidate_budget": retry_batch_size,
                                "first_attempt": first_error.diagnostics,
                                "retry_attempt": retry_error.diagnostics,
                                "error": retry_error.reason,
                            }
                            campaign_report.planning_failures.append(failure)
                            logger.warning(
                                "Skipping campaign round %s after bounded "
                                "planning recovery failed: %s",
                                iteration,
                                retry_error,
                            )
                            self.live_progress.update(
                                phase="planning_skipped",
                                detail=(
                                    f"Skipped campaign round {iteration}: bounded "
                                    "planning and one recovery attempt failed"
                                ),
                                candidates_total=0,
                                simulations_total=0,
                            )
                            self._touch_campaign(campaign)
                            continue
                planning_size = batch_size + spare
                proposal = constrain_planner_proposal(
                    planned_proposal,
                    planning_size,
                )
                if root_hypothesis is None:
                    root_hypothesis = proposal.hypothesis.model_copy(deep=True)
                    if autonomous:
                        campaign_idea = root_hypothesis.title
                        campaign.idea = campaign_idea
                        self.live_progress.update(
                            label=campaign_idea,
                            detail=(
                                "Discovered root hypothesis; preparing "
                                "campaign round 1"
                            ),
                        )
                    proposal = self._prepare_campaign_proposal(
                        proposal,
                        root_hypothesis,
                        iteration=iteration,
                        batch_size=planning_size,
                    )
                else:
                    proposal = self._prepare_campaign_proposal(
                        proposal,
                        root_hypothesis,
                        iteration=iteration,
                        batch_size=planning_size,
                        default_parent_id=best_candidate_id,
                        valid_parent_ids=campaign_candidate_ids,
                    )
                    if not handoff:
                        proposal = self._inject_negative_sharpe_sign_flip(
                            proposal,
                            campaign_report,
                            iteration=iteration,
                            batch_size=planning_size,
                        )
                        proposal = self._inject_turnover_smoothing(
                            proposal,
                            campaign_report,
                            iteration=iteration,
                            batch_size=planning_size,
                        )

                campaign_report.reserved_simulations = min(
                    batch_size, len(proposal.candidates)
                )
                save_checkpoint(campaign_report)
                try:
                    report = self.execute_proposal(
                        campaign_idea,
                        proposal,
                        simulate=True,
                        campaign_id=campaign.id,
                        iteration_number=iteration,
                        excluded_expression_hashes=seen_expression_hashes,
                        spare_candidates=spare,
                        max_compiled=batch_size,
                    )
                except ExpressionValidationError as compile_error:
                    failed_round = self.last_report
                    if failed_round is None or failed_round.compiled:
                        raise
                    # Every candidate failed local validation, so nothing
                    # was simulated. Keep the errors as feedback and replan
                    # in the next round instead of ending the campaign.
                    campaign_report.reserved_simulations = 0
                    campaign_report.rounds.append(failed_round)
                    campaign_report.planning_failures.append(
                        {
                            "iteration": iteration,
                            "status": "COMPILE_FAILED",
                            "error": str(compile_error),
                            "compile_errors": dict(
                                failed_round.compile_errors
                            ),
                        }
                    )
                    logger.warning(
                        "Campaign round %s compiled no candidates; "
                        "replanning with the errors as feedback: %s",
                        iteration,
                        compile_error,
                    )
                    self.live_progress.update(
                        phase="planning_recovery",
                        detail=(
                            f"Round {iteration}: no candidate compiled; "
                            "replanning with the errors"
                        ),
                    )
                    if campaign.root_hypothesis_id is None:
                        campaign.root_hypothesis_id = root_hypothesis.id
                    campaign.rounds_completed = iteration
                    self._touch_campaign(campaign)
                    continue
                if planning_diagnostics:
                    report.planning_diagnostics = planning_diagnostics
                    self.repository.save_event(
                        report.run.id,
                        "planner.completed",
                        planning_diagnostics,
                    )
                campaign_report.rounds.append(report)
                if campaign.root_hypothesis_id is None:
                    campaign.root_hypothesis_id = root_hypothesis.id
                campaign_candidate_ids.update(
                    item.candidate.id for item in report.compiled
                )
                seen_expression_hashes.update(
                    item.expression_hash for item in report.compiled
                )
                campaign.rounds_completed = iteration
                campaign.simulations_used += (
                    report.simulation_attempts or len(report.compiled)
                )
                campaign_report.reserved_simulations = 0

                ranked = sorted(
                    (
                        (campaign_candidate_score(decision), decision)
                        for decision in report.evaluations
                    ),
                    key=lambda item: item[0],
                    reverse=True,
                )
                round_improved = False
                if ranked:
                    round_score, round_best = ranked[0]
                    if (
                        best_score is None
                        or round_score
                        >= best_score + policy.minimum_score_improvement
                    ):
                        best_score = round_score
                        best_candidate_id = round_best.candidate_id
                        campaign.best_score = round_score
                        campaign.best_candidate_id = round_best.candidate_id
                        round_improved = True
                campaign.stalled_rounds = (
                    0 if round_improved else campaign.stalled_rounds + 1
                )

                if any(item.accepted for item in report.evaluations):
                    if accepted_round is None:
                        accepted_round = iteration
                if (
                    accepted_round is not None
                    and iteration - accepted_round
                    >= policy.confirmation_rounds
                ):
                    campaign.status = CampaignStatus.ACCEPTED
                    campaign.stop_reason = (
                        "accepted candidate followed by the configured "
                        "controlled confirmation rounds"
                    )
                if campaign.status == CampaignStatus.ACCEPTED:
                    self._touch_campaign(campaign)
                    break
                if (
                    accepted_round is None
                    and campaign.stalled_rounds
                    >= policy.stop_after_stalled_rounds
                ):
                    campaign.status = CampaignStatus.STALLED
                    campaign.stop_reason = (
                        "no meaningful score improvement for "
                        f"{campaign.stalled_rounds} rounds"
                    )
                    self._touch_campaign(campaign)
                    break

                self._touch_campaign(campaign)

            if campaign.status == CampaignStatus.ACTIVE:
                if accepted_round is not None:
                    campaign.status = CampaignStatus.ACCEPTED
                    campaign.stop_reason = (
                        "accepted candidate found before campaign budget ended"
                    )
                elif campaign.simulations_used >= policy.max_total_simulations:
                    campaign.status = CampaignStatus.BUDGET_EXHAUSTED
                    campaign.stop_reason = "total simulation budget exhausted"
                else:
                    campaign.status = CampaignStatus.COMPLETED
                    campaign.stop_reason = "maximum campaign rounds completed"
                    if campaign_report.planning_failures:
                        campaign.stop_reason += (
                            f"; {len(campaign_report.planning_failures)} "
                            "planning round(s) skipped after bounded recovery"
                        )
            self._touch_campaign(campaign)
            if owns_progress:
                self.live_progress.complete(
                    f"Campaign {campaign.status}: "
                    f"{campaign.rounds_completed} rounds, "
                    f"{campaign.simulations_used} simulations, "
                    f"{len(campaign_report.planning_failures)} planning "
                    "rounds skipped"
                )
            return campaign_report
        except Exception as exc:
            campaign.status = CampaignStatus.FAILED
            campaign.error = str(exc)
            campaign.stop_reason = "campaign execution failed"
            campaign_report.failure_phase = self._current_progress_phase(
                "campaign"
            )
            campaign_report.error_type = type(exc).__name__
            campaign_report.partial = True
            partial_round = self.last_report
            if (
                partial_round is not None
                and partial_round.run.campaign_id == campaign.id
                and partial_round.failure_phase in {"grounding", "compiling"}
            ):
                # Nothing reached BRAIN, so nothing was spent.
                campaign_report.reserved_simulations = 0
            if (
                partial_round is not None
                and partial_round.run.campaign_id == campaign.id
                and all(
                    item.run.id != partial_round.run.id
                    for item in campaign_report.rounds
                )
            ):
                campaign_report.rounds.append(partial_round)
            self._touch_campaign(campaign)
            if owns_progress:
                self.live_progress.fail(str(exc))
            raise

    def check_written_round(
        self,
        proposal: ResearchProposal,
        *,
        resume: CampaignReport | None = None,
    ) -> tuple[list[CompiledCandidate], dict[str, str]]:
        """Compile a written round exactly as it would run, without BRAIN.

        Returns the compiled candidates and an error per rejected name.
        """

        root = root_hypothesis_of(resume)
        prepared = self._prepare_campaign_proposal(
            proposal,
            root or proposal.hypothesis,
            iteration=2 if root else 1,
            batch_size=len(proposal.candidates),
        )
        prepared = self._apply_locked_context(prepared)
        compiler = FastExprCompiler(
            operators=self.catalog.operators,
            fields=self.catalog.fields,
            policy=self.policy,
        )
        tested = {
            item.expression_hash
            for report in (resume.rounds if resume else [])
            if not report.partial
            for item in report.compiled
        }
        compiled: list[CompiledCandidate] = []
        errors: dict[str, str] = {}
        for candidate in prepared.candidates:
            repaired, _ = compiler.repair_redundant_vector_reducers(candidate)
            try:
                item = compiler.compile(repaired)
            except ExpressionValidationError as exc:
                errors[candidate.name] = str(exc)
                continue
            if item.expression_hash in tested:
                errors[candidate.name] = (
                    "already tested in this campaign, or repeated in this round"
                )
                continue
            tested.add(item.expression_hash)
            compiled.append(item)
        return compiled, errors

    def discover_campaign(
        self,
        *,
        simulate: bool = True,
        campaign_policy: CampaignPolicy | None = None,
    ) -> CampaignReport:
        """Discover a root hypothesis and improve it as a campaign."""

        return self.run_campaign(
            None,
            simulate=simulate,
            campaign_policy=campaign_policy,
        )

    @staticmethod
    def _prepare_campaign_proposal(
        proposal: ResearchProposal,
        root_hypothesis: HypothesisSpec,
        *,
        iteration: int,
        batch_size: int,
        default_parent_id: str | None = None,
        valid_parent_ids: set[str] | None = None,
    ) -> ResearchProposal:
        """Freeze the economic thesis while allowing implementation learning."""

        proposed_hypothesis = proposal.hypothesis
        proposed_recommendation = (
            proposed_hypothesis.settings_recommendation.model_copy(deep=True)
        )
        if iteration > 1:
            root_settings = (
                root_hypothesis.settings_recommendation.baseline
            )
            proposed_recommendation = proposed_recommendation.model_copy(
                deep=True,
                update={
                    "baseline": _with_structural_settings(
                        proposed_recommendation.baseline,
                        root_settings,
                    ),
                    "alternatives": [
                        _with_structural_settings(settings, root_settings)
                        for settings in proposed_recommendation.alternatives
                    ],
                },
            )
        hypothesis = proposed_hypothesis.model_copy(
            deep=True,
            update={
                "id": (
                    root_hypothesis.id
                    if iteration == 1
                    else str(uuid4())
                ),
                "title": root_hypothesis.title,
                "economic_rationale": root_hypothesis.economic_rationale,
                "expected_direction": root_hypothesis.expected_direction,
                "asset_classes": root_hypothesis.asset_classes,
                "research_domains": root_hypothesis.research_domains,
                "mechanisms": root_hypothesis.mechanisms,
                "catalysts": root_hypothesis.catalysts,
                "horizon_days": root_hypothesis.horizon_days,
                "expected_turnover": root_hypothesis.expected_turnover,
                "settings_recommendation": proposed_recommendation,
                "falsification_conditions": (
                    root_hypothesis.falsification_conditions
                ),
                "candidate_budget": batch_size,
            },
        )
        prepared_candidates = []
        for candidate in proposal.candidates:
            variation_type = candidate.variation_type
            if iteration > 1 and variation_type == "baseline":
                variation_type = "alternative_implementation"
            parent_candidate_id = candidate.parent_candidate_id
            if iteration == 1:
                parent_candidate_id = None
            elif (
                valid_parent_ids is not None
                and parent_candidate_id not in valid_parent_ids
            ):
                parent_candidate_id = default_parent_id
            prepared_candidates.append(
                candidate.model_copy(
                    deep=True,
                    update={
                        "hypothesis_id": hypothesis.id,
                        "iteration_number": iteration,
                        "parent_candidate_id": parent_candidate_id,
                        "variation_type": variation_type,
                        "variation_rationale": (
                            candidate.variation_rationale
                            if iteration == 1
                            or candidate.variation_rationale
                            != "Initial implementation of the hypothesis."
                            else candidate.rationale
                        ),
                        "settings": (
                            _with_structural_settings(
                                candidate.settings,
                                root_hypothesis.settings_recommendation.baseline,
                            )
                            if iteration > 1
                            else candidate.settings
                        ),
                    },
                )
            )
        return ResearchProposal(
            hypothesis=hypothesis,
            candidates=prepared_candidates,
        )

    def _campaign_iteration_prompt(
        self,
        campaign_report: CampaignReport,
        root_hypothesis: HypothesisSpec | None,
        *,
        batch_size: int,
        best_candidate_id: str | None,
        seen_expression_hashes: set[str],
        spare_candidates: int = 0,
    ) -> str:
        rows = result_rows(campaign_report, score=campaign_candidate_score)
        warning = direction_warning(rows)
        # Once the inverted sign is the one that works, refine only that
        # direction; the planner otherwise drifts back to the losing sign.
        parents = refinement_parents(
            [row for row in rows if row["in_sign_flip_lineage"]]
            if warning
            else rows
        )
        refine = refinement_slots(batch_size, has_parents=bool(parents))
        explore = batch_size - refine
        compile_errors = []
        for report in campaign_report.rounds:
            names = {
                item.id: item.name
                for item in (report.proposal.candidates if report.proposal else [])
            }
            for candidate_id, error in report.compile_errors.items():
                compile_errors.append(
                    {"candidate": names.get(candidate_id, candidate_id), "error": error}
                )
        compile_errors = compile_errors[-12:]
        tested_expressions = sorted(
            {
                item.fastexpr
                for report in campaign_report.rounds
                for item in report.compiled
            }
        )
        cost_note = cost_sensitive_region_note(rows)
        parent_lines = "\n".join(
            f"- {row['candidate_id']}: {row['fastexpr']}\n"
            f"  Sharpe {row['sharpe']} (risk-neutralized "
            f"{row['risk_neutralized_sharpe']}), holdings {row['holdings']}, "
            f"fitness {row['fitness']}, "
            f"turnover {row['turnover']}, failed checks "
            f"{', '.join(row['failed_checks']) or 'none'}\n"
            f"  settings {json.dumps(row['settings'])}\n"
            f"  diagnosis: {'; '.join(row['diagnosis'])}"
            for row in parents
        ) or "- none yet: use every slot to explore"
        return (
            "Continue the existing hypothesis campaign. Do not originate a "
            "different economic hypothesis or relabel it after seeing results. "
            f"Generate exactly {batch_size + spare_candidates} candidates: "
            f"{refine} REFINE slots and {explore} EXPLORE slots, "
            + (
                f"followed by {spare_candidates} spare EXPLORE candidate(s) "
                "that are simulated only if an earlier one fails to compile. "
                if spare_candidates
                else ""
            )
            + "Never repeat a prior expression.\n\n"
            + (warning + "\n\n" if warning else "")
            + (cost_note + "\n\n" if cost_note else "")
            + CAMPAIGN_REFINEMENT_INSTRUCTIONS
            + "\n\nRoot hypothesis:\n"
            + json.dumps(
                root_hypothesis.model_dump(mode="json")
                if root_hypothesis
                else {},
                allow_nan=False,
            )
            + "\n\nBest candidate ID:\n"
            + str(best_candidate_id)
            + "\n\nRefinement parents (best first):\n"
            + parent_lines
            + "\n\nAll simulated results so far, best first, with a "
            "rule-based diagnosis for each:\n"
            + json.dumps(rows, allow_nan=False)
            + "\n\nGrounded catalog from earlier rounds (already verified, "
            "no need to search again):\n"
            + json.dumps(grounded_catalog(campaign_report), allow_nan=False)
            + "\n\nAlready tested expressions. Do NOT propose any of "
            "these again, even with a new name:\n"
            + json.dumps(tested_expressions, allow_nan=False)
            + "\n\nRecent compile errors to avoid (these candidates were "
            "never simulated):\n"
            + json.dumps(compile_errors, allow_nan=False, default=str)
            + "\n\nPreviously simulated expression hashes:\n"
            + json.dumps(sorted(seen_expression_hashes))
        )

    @staticmethod
    def _inject_negative_sharpe_sign_flip(
        proposal: ResearchProposal,
        campaign_report: CampaignReport,
        *,
        iteration: int,
        batch_size: int,
    ) -> ResearchProposal:
        """Invert one newly observed strong-negative implementation."""

        flip_threshold = sign_flip_sharpe_threshold()
        candidates_by_id = {}
        already_flipped_parent_ids = set()
        negative_candidates = []
        for report in campaign_report.rounds:
            if report.proposal:
                for candidate in report.proposal.candidates:
                    candidates_by_id[candidate.id] = candidate
                    if (
                        candidate.variation_type == "sign_flip"
                        and candidate.parent_candidate_id
                    ):
                        already_flipped_parent_ids.add(
                            candidate.parent_candidate_id
                        )
            for decision in report.evaluations:
                sharpe = _finite_metric(decision.metrics, "sharpe")
                parent = candidates_by_id.get(decision.candidate_id)
                if (
                    parent is not None
                    and sharpe <= flip_threshold
                    and parent.variation_type != "sign_flip"
                ):
                    negative_candidates.append((sharpe, parent))

        negative_candidates = [
            item
            for item in negative_candidates
            if item[1].id not in already_flipped_parent_ids
        ]
        if not negative_candidates:
            return proposal
        sharpe, parent = min(negative_candidates, key=lambda item: item[0])
        parent_expression = parent.expression
        if (
            parent_expression.kind == "operator"
            and parent_expression.operator == "reverse"
            and len(parent_expression.arguments) == 1
        ):
            flipped_expression = parent_expression.arguments[0].model_copy(
                deep=True
            )
        else:
            flipped_expression = parent_expression.model_copy(
                deep=True,
                update={
                    "kind": "operator",
                    "operator": "reverse",
                    "field_id": None,
                    "literal": None,
                    "arguments": [parent_expression.model_copy(deep=True)],
                },
            )

        recommendation = (
            proposal.hypothesis.settings_recommendation.model_copy(
                deep=True,
                update={
                    "baseline": parent.settings.model_copy(deep=True),
                    "alternatives": [],
                    "evidence_label": "emerging",
                    "evidence_summary": (
                        f"Candidate {parent.id} produced Sharpe {sharpe:.4f}, "
                        f"at or below {flip_threshold}, providing evidence that "
                        "its implementation orientation is reversed."
                    ),
                    "rationale": (
                        "Invert the full expression while keeping every "
                        "simulation setting fixed, then refine only after the "
                        "controlled sign test is measured."
                    ),
                },
            )
        )
        hypothesis = proposal.hypothesis.model_copy(
            deep=True,
            update={"settings_recommendation": recommendation},
        )
        flipped = parent.model_copy(
            deep=True,
            update={
                "id": str(uuid4()),
                "hypothesis_id": hypothesis.id,
                "name": f"Sign-flipped {parent.name}"[:200],
                "rationale": (
                    f"Sharpe {sharpe:.4f} is at or below {flip_threshold}, so "
                    "invert the full signal and preserve all other "
                    "implementation choices."
                ),
                "expression": flipped_expression,
                "settings": parent.settings.model_copy(deep=True),
                "settings_role": "baseline",
                "settings_rationale": (
                    "Keep the parent settings unchanged so only signal sign "
                    "is tested."
                ),
                "parent_candidate_id": parent.id,
                "iteration_number": iteration,
                "variation_type": "sign_flip",
                "variation_rationale": (
                    f"Deterministic sign inversion triggered by Sharpe "
                    f"{sharpe:.4f} at or below {flip_threshold}."
                ),
            },
        )
        remaining = []
        for candidate in proposal.candidates:
            if len(remaining) >= batch_size - 1:
                break
            remaining.append(
                candidate.model_copy(
                    deep=True,
                    update={
                        "hypothesis_id": hypothesis.id,
                        "settings": parent.settings.model_copy(deep=True),
                        "settings_role": "baseline",
                        "settings_rationale": (
                            "Use the sign-flip parent's settings so this round "
                            "does not confound implementation and settings."
                        ),
                    },
                )
            )
        return ResearchProposal(
            hypothesis=hypothesis,
            candidates=[flipped, *remaining],
        )

    @staticmethod
    def _inject_turnover_smoothing(
        proposal: ResearchProposal,
        campaign_report: CampaignReport,
        *,
        iteration: int,
        batch_size: int,
        thresholds: EvaluationThresholds | None = None,
    ) -> ResearchProposal:
        """Smooth the best candidate whose only route forward is lower turnover.

        High turnover is the most common gate failure and has a mechanical
        first fix, so the round tests it deterministically instead of hoping
        the planner tries it. The parent expression is wrapped in
        ``ts_decay_linear`` with the round's baseline settings.
        """

        if batch_size < 3:
            return proposal
        limits = thresholds or EvaluationThresholds()
        candidates_by_id: dict[str, AlphaCandidate] = {}
        existing = {
            candidate.expression.model_dump_json()
            for candidate in proposal.candidates
        }
        for report in campaign_report.rounds:
            if report.proposal:
                for candidate in report.proposal.candidates:
                    candidates_by_id[candidate.id] = candidate
                    existing.add(candidate.expression.model_dump_json())

        rows = result_rows(campaign_report, score=campaign_candidate_score)
        chosen: tuple[dict[str, Any], AlphaCandidate, ExpressionNode, int] | None
        chosen = None
        for row in rows:
            turnover = row["turnover"]
            parent = candidates_by_id.get(row["candidate_id"])
            if parent is None or turnover is None:
                continue
            if turnover <= limits.max_turnover:
                continue
            for window in SMOOTHING_WINDOWS:
                smoothed = ExpressionNode(
                    kind="operator",
                    operator="ts_decay_linear",
                    arguments=[
                        parent.expression.model_copy(deep=True),
                        ExpressionNode(kind="literal", literal=window),
                    ],
                )
                if smoothed.model_dump_json() not in existing:
                    chosen = (row, parent, smoothed, window)
                    break
            if chosen:
                break
        if chosen is None:
            return proposal

        row, parent, smoothed, window = chosen
        baseline = proposal.hypothesis.settings_recommendation.baseline
        candidate = parent.model_copy(
            deep=True,
            update={
                "id": str(uuid4()),
                "name": f"Smoothed ({window}d) {parent.name}"[:200],
                "rationale": (
                    f"Turnover {row['turnover']} exceeds "
                    f"{limits.max_turnover}; a {window}-day linear decay "
                    "keeps the signal while trading less."
                ),
                "expression": smoothed,
                "settings": baseline.model_copy(deep=True),
                "settings_role": "baseline",
                "settings_rationale": (
                    "Uses this round's baseline settings so only the "
                    "smoothing differs from the parent implementation."
                ),
                "parent_candidate_id": parent.id,
                "iteration_number": iteration,
                "variation_type": "refine_promising",
                "variation_rationale": (
                    f"Deterministic turnover fix: ts_decay_linear(parent, "
                    f"{window}) because turnover {row['turnover']} is above "
                    f"{limits.max_turnover}."
                ),
            },
        )
        return _fit_injected_candidates(proposal, [candidate], batch_size)

    def _apply_locked_context(
        self,
        proposal: ResearchProposal,
    ) -> ResearchProposal:
        """Force user-chosen structural settings onto every candidate."""

        if not self.locked_context_fields:
            return proposal
        locked = {
            name: getattr(self.config, name)
            for name in self.locked_context_fields
        }

        def pin(settings: BrainConfig) -> BrainConfig:
            return settings.model_copy(update=locked)

        recommendation = proposal.hypothesis.settings_recommendation
        hypothesis = proposal.hypothesis.model_copy(
            deep=True,
            update={
                "settings_recommendation": recommendation.model_copy(
                    deep=True,
                    update={
                        "baseline": pin(recommendation.baseline),
                        "alternatives": [
                            pin(item) for item in recommendation.alternatives
                        ],
                    },
                )
            },
        )
        return ResearchProposal(
            hypothesis=hypothesis,
            candidates=[
                candidate.model_copy(
                    deep=True,
                    update={
                        "hypothesis_id": hypothesis.id,
                        "settings": pin(candidate.settings),
                    },
                )
                for candidate in proposal.candidates
            ],
        )

    def _touch_campaign(self, campaign: ResearchCampaign) -> None:
        campaign.updated_at = datetime.now(timezone.utc)
        self.repository.update_campaign(campaign)

    def _current_progress_phase(self, default: str) -> str:
        snapshot = self.live_progress.snapshot
        if snapshot is None or snapshot.phase == "failed":
            return default
        return snapshot.phase

    def _failed_planning_report(
        self,
        idea: str,
        error: Exception,
        *,
        planner: AlphaResearchPlanner | None,
    ) -> ResearchReport:
        now = datetime.now(timezone.utc)
        run = ResearchRun(
            idea=idea,
            model=self.model,
            status=RunStatus.FAILED,
            error=str(error),
            updated_at=now,
        )
        return ResearchReport(
            run=run,
            planning_diagnostics=(
                planner.last_diagnostics if planner is not None else {}
            ),
            failure_phase=self._current_progress_phase("planning"),
            error_type=type(error).__name__,
            partial=True,
        )

    @staticmethod
    def _completion_detail(report: ResearchReport) -> str:
        accepted = sum(item.accepted for item in report.evaluations)
        return (
            f"Run {report.run.status}: {len(report.simulations)} simulations, "
            f"{accepted} accepted"
        )

    def execute_proposal(
        self,
        idea: str,
        proposal: ResearchProposal,
        *,
        simulate: bool = False,
        campaign_id: str | None = None,
        iteration_number: int = 1,
        excluded_expression_hashes: set[str] | None = None,
        spare_candidates: int = 0,
        max_compiled: int | None = None,
    ) -> ResearchReport:
        """Validate, compile, and optionally simulate one proposal.

        ``max_compiled`` caps how many candidates are compiled for
        simulation; candidates after the cap are unused spares.
        ``spare_candidates`` lets a proposal exceed the policy ceiling by
        that many spares.
        """

        run = ResearchRun(
            idea=idea,
            model=self.model,
            hypothesis_id=proposal.hypothesis.id,
            campaign_id=campaign_id,
            iteration_number=iteration_number,
        )
        proposal = self._apply_locked_context(proposal)
        report = ResearchReport(run=run, proposal=proposal)
        self.last_report = report
        self.repository.create_run(run)
        owns_progress = not self.live_progress.active
        if owns_progress:
            self.live_progress.start(
                idea,
                run_id=run.id,
                phase="grounding",
                detail="Validating the hypothesis and account settings",
            )
        else:
            self.live_progress.update(
                run_id=run.id,
                phase="grounding",
                detail="Validating the hypothesis and account settings",
            )

        try:
            allowed = self.policy.max_candidates_per_run + max(0, spare_candidates)
            if len(proposal.candidates) > allowed:
                raise ValueError(
                    f"proposal has {len(proposal.candidates)} candidates; policy allows "
                    f"{allowed}"
                )
            recommendation = proposal.hypothesis.settings_recommendation
            account_options = self.catalog.get_setting_options(self.config)
            for settings in (
                recommendation.baseline,
                *recommendation.alternatives,
            ):
                _validate_simulation_settings(
                    settings,
                    account_options,
                    fallback_config=self.config,
                )
            self.repository.save_hypothesis(
                run.id,
                proposal.hypothesis,
                recommendation.baseline,
            )
            self._transition(run, RunStatus.GROUNDED)

            self.live_progress.update(
                phase="compiling",
                detail="Compiling candidate 1",
                candidates_total=len(proposal.candidates),
                candidates_completed=0,
            )
            compiler = FastExprCompiler(
                operators=self.catalog.operators,
                fields=self.catalog.fields,
                policy=self.policy,
            )
            current_run_hashes: dict[str, str] = {}
            for index, candidate in enumerate(proposal.candidates):
                if (
                    max_compiled is not None
                    and len(report.compiled) >= max_compiled
                ):
                    self.repository.save_event(
                        run.id,
                        "candidate.spare_unused",
                        {
                            "candidate_ids": [
                                item.id
                                for item in proposal.candidates[index:]
                            ]
                        },
                    )
                    break
                self.live_progress.update(
                    phase="compiling",
                    detail=(
                        f"Compiling candidate {index + 1} / "
                        f"{len(proposal.candidates)}"
                    ),
                    candidates_completed=index,
                )
                try:
                    compiled = compiler.compile(candidate)
                except ExpressionValidationError as exc:
                    repaired_candidate, repairs = (
                        compiler.repair_redundant_vector_reducers(candidate)
                    )
                    if repairs:
                        try:
                            compiled = compiler.compile(repaired_candidate)
                        except ExpressionValidationError as repaired_exc:
                            report.compile_errors[candidate.id] = str(repaired_exc)
                            self.repository.save_event(
                                run.id,
                                "candidate.compile_failed",
                                {
                                    "candidate": repaired_candidate,
                                    "error": str(repaired_exc),
                                    "original_error": str(exc),
                                    "attempted_repairs": repairs,
                                },
                            )
                            continue
                        proposal.candidates[index] = repaired_candidate
                        self.repository.save_event(
                            run.id,
                            "candidate.compile_repaired",
                            {
                                "candidate_id": candidate.id,
                                "original_expression": candidate.expression,
                                "repaired_expression": (
                                    repaired_candidate.expression
                                ),
                                "original_error": str(exc),
                                "repairs": repairs,
                            },
                        )
                    else:
                        report.compile_errors[candidate.id] = str(exc)
                        self.repository.save_event(
                            run.id,
                            "candidate.compile_failed",
                            {"candidate": candidate, "error": str(exc)},
                        )
                        continue
                if (
                    excluded_expression_hashes
                    and compiled.expression_hash in excluded_expression_hashes
                ):
                    report.compile_errors[candidate.id] = (
                        "expression already tested in this campaign"
                    )
                    self.repository.save_event(
                        run.id,
                        "candidate.duplicate_skipped",
                        {
                            "candidate_id": candidate.id,
                            "expression_hash": compiled.expression_hash,
                        },
                    )
                    continue
                duplicate_candidate_id = current_run_hashes.get(
                    compiled.expression_hash
                )
                if duplicate_candidate_id is not None:
                    report.compile_errors[candidate.id] = (
                        "duplicate expression and settings within this run"
                    )
                    self.repository.save_event(
                        run.id,
                        "candidate.duplicate_skipped",
                        {
                            "candidate_id": candidate.id,
                            "duplicate_of_candidate_id": duplicate_candidate_id,
                            "expression_hash": compiled.expression_hash,
                            "scope": "run",
                        },
                    )
                    continue
                current_run_hashes[compiled.expression_hash] = candidate.id
                report.compiled.append(compiled)
                self.repository.save_candidate(run.id, compiled)

            self.live_progress.update(
                phase="compiling",
                detail=(
                    f"Compiled {len(report.compiled)} of "
                    f"{len(proposal.candidates)} candidates"
                ),
                candidates_completed=len(proposal.candidates),
            )
            if not report.compiled:
                details = "; ".join(
                    f"{candidate_id}: {error}"
                    for candidate_id, error in report.compile_errors.items()
                )
                raise ExpressionValidationError(
                    "no candidate passed deterministic compilation"
                    + (f": {details}" if details else "")
                )
            self._transition(run, RunStatus.COMPILED)
            self._transition(run, RunStatus.VALIDATED)

            if not simulate:
                if owns_progress:
                    self.live_progress.complete(
                        self._completion_detail(report)
                    )
                return report
            if self.catalog.session is None:
                raise RuntimeError("simulation requires an authenticated BRAIN session")

            self._transition(run, RunStatus.SIMULATING)
            self.live_progress.update(
                phase="simulating",
                detail="Submitting candidates to BRAIN",
                simulations_total=len(report.compiled),
                simulations_completed=0,
                statistics_completed=0,
            )
            executor = BrainExecutor(
                session=self.catalog.session,
                compiler=compiler,
                policy=self.policy,
            )

            def simulation_progress(
                stage: str,
                completed: int,
                total: int,
            ) -> None:
                if stage == "statistics":
                    self.live_progress.update(
                        phase="simulating",
                        detail="Retrieving statistics and correlation checks",
                        simulations_total=total,
                        statistics_completed=completed,
                    )
                else:
                    self.live_progress.update(
                        phase="simulating",
                        detail="Running BRAIN simulations",
                        simulations_total=total,
                        simulations_completed=completed,
                    )

            report.simulations = executor.simulate(
                [item.candidate for item in report.compiled],
                progress_callback=simulation_progress,
            )
            report.simulation_attempts = int(getattr(executor, "attempts", 0) or 0)
            self.live_progress.update(
                phase="evaluating",
                detail="Evaluating simulation 1",
                simulations_total=len(report.simulations),
                simulations_completed=len(report.simulations),
                statistics_completed=len(report.simulations),
                evaluations_completed=0,
                alphas_generated=sum(
                    item.alpha_id is not None for item in report.simulations
                ),
            )
            evaluator = DeterministicEvaluator()
            for index, outcome in enumerate(report.simulations):
                self.repository.save_simulation(run.id, outcome)
                decision = evaluator.evaluate(outcome)
                report.evaluations.append(decision)
                self.repository.save_evaluation(run.id, decision)
                self.progress_notifier.maybe_notify()
                self.live_progress.update(
                    phase="evaluating",
                    detail=(
                        f"Evaluated simulation {index + 1} / "
                        f"{len(report.simulations)}"
                    ),
                    accepted=sum(
                        item.accepted for item in report.evaluations
                    ),
                    evaluations_completed=index + 1,
                )

            self._transition(run, RunStatus.EVALUATED)
            final_status = (
                RunStatus.ACCEPTED
                if any(item.accepted for item in report.evaluations)
                else RunStatus.REJECTED
            )
            self._transition(run, final_status)
            if owns_progress:
                self.live_progress.complete(
                    self._completion_detail(report)
                )
            return report
        except Exception as exc:
            run.error = str(exc)
            report.failure_phase = self._current_progress_phase("execution")
            report.error_type = type(exc).__name__
            report.partial = True
            self._transition(run, RunStatus.FAILED, error=str(exc))
            if owns_progress:
                self.live_progress.fail(str(exc))
            raise

    def _transition(
        self,
        run: ResearchRun,
        status: RunStatus,
        **values: Any,
    ) -> None:
        run.status = status
        run.updated_at = datetime.now(timezone.utc)
        for key, value in values.items():
            if hasattr(run, key):
                setattr(run, key, value)
        self.repository.update_run(run.id, status, **values)
