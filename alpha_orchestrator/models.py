"""Validated contracts shared by agents, tools, BRAIN, and persistence."""

from __future__ import annotations

import hashlib
import json
import os
from datetime import datetime, timezone
from enum import Enum
from typing import Any, Literal, Optional
from uuid import UUID, uuid4

from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator


class RunStatus(str, Enum):
    PROPOSED = "PROPOSED"
    GROUNDED = "GROUNDED"
    COMPILED = "COMPILED"
    VALIDATED = "VALIDATED"
    SIMULATING = "SIMULATING"
    EVALUATED = "EVALUATED"
    ACCEPTED = "ACCEPTED"
    REJECTED = "REJECTED"
    NEEDS_REVISION = "NEEDS_REVISION"
    FAILED = "FAILED"


class CampaignStatus(str, Enum):
    ACTIVE = "ACTIVE"
    ACCEPTED = "ACCEPTED"
    STALLED = "STALLED"
    BUDGET_EXHAUSTED = "BUDGET_EXHAUSTED"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"


class AssetClass(str, Enum):
    EQUITIES = "equities"


class ResearchDomain(str, Enum):
    MACRO = "macro"
    FUNDAMENTALS = "fundamentals"
    VALUATION = "valuation"
    EARNINGS = "earnings"
    ESTIMATES = "estimates"
    NEWS_SENTIMENT = "news_sentiment"
    LIQUIDITY_FLOWS = "liquidity_flows"
    VOLATILITY = "volatility"
    TECHNICAL = "technical"
    CORPORATE_ACTIONS = "corporate_actions"
    ALTERNATIVE_DATA = "alternative_data"
    MULTI_FACTOR = "multi_factor"


class AlphaMechanism(str, Enum):
    MOMENTUM = "momentum"
    MEAN_REVERSION = "mean_reversion"
    SURPRISE = "surprise"
    INFORMATION_DIFFUSION = "information_diffusion"
    QUALITY = "quality"
    CARRY = "carry"
    RELATIVE_VALUE = "relative_value"
    RISK_PREMIUM = "risk_premium"
    SEASONALITY = "seasonality"
    EVENT_DRIVEN = "event_driven"


class ResearchCatalyst(str, Enum):
    EARNINGS_RELEASE = "earnings_release"
    ANALYST_REVISION = "analyst_revision"
    MACRO_RELEASE = "macro_release"
    CORPORATE_ACTION = "corporate_action"
    NEWS_EVENT = "news_event"
    NONE = "none"


class BrainConfig(BaseModel):
    instrument_type: str = "EQUITY"
    region: str = "USA"
    universe: str = "TOP3000"
    delay: Literal[0, 1] = 1
    decay: int = Field(default=0, ge=0)
    neutralization: str = "INDUSTRY"
    truncation: float = Field(default=0.08, ge=0, le=1)
    pasteurization: Literal["ON", "OFF"] = "ON"
    test_period: str = "P0Y0M0D"
    unit_handling: Literal["VERIFY"] = "VERIFY"
    nan_handling: Literal["ON", "OFF"] = "OFF"
    max_trade: Literal["ON", "OFF"] = "OFF"

    @field_validator("neutralization")
    @classmethod
    def normalize_neutralization(cls, value: str) -> str:
        normalized = value.strip().upper()
        if not normalized or not all(
            character.isalnum() or character == "_"
            for character in normalized
        ):
            raise ValueError(
                "neutralization must be a non-empty account setting identifier"
            )
        return normalized


STRUCTURAL_SETTING_FIELDS = (
    "instrument_type",
    "region",
    "universe",
    "delay",
    "test_period",
    "unit_handling",
)
TUNABLE_SETTING_FIELDS = (
    "neutralization",
    "decay",
    "truncation",
    "pasteurization",
    "nan_handling",
    "max_trade",
)


def settings_fingerprint(settings: BrainConfig) -> str:
    """Stable identity for an exact simulation configuration."""

    payload = settings.model_dump(mode="json")
    return hashlib.sha256(
        json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    ).hexdigest()


def structural_settings_signature(settings: BrainConfig) -> tuple[Any, ...]:
    """Fields that must remain fixed in a controlled settings comparison."""

    return tuple(getattr(settings, field) for field in STRUCTURAL_SETTING_FIELDS)


def canonical_uuid(value: Any = None) -> str:
    """Return a canonical UUID, replacing missing or provider-invented IDs."""

    try:
        return str(UUID(str(value)))
    except (TypeError, ValueError, AttributeError):
        return str(uuid4())


def differing_tunable_settings(
    baseline: BrainConfig,
    alternative: BrainConfig,
) -> list[str]:
    return [
        field
        for field in TUNABLE_SETTING_FIELDS
        if getattr(baseline, field) != getattr(alternative, field)
    ]



class _TrimsOverlongText(BaseModel):
    """Trim provider text and lists to their declared maximum length.

    A model that writes one 1,200-character narrative field should not
    discard an otherwise valid research plan. Only free-text and list fields
    with a ``max_length`` are trimmed; every other rule still applies.
    """

    @model_validator(mode="before")
    @classmethod
    def _trim_overlong(cls, value: Any) -> Any:
        if not isinstance(value, dict):
            return value
        trimmed = dict(value)
        for name, info in cls.model_fields.items():
            if name not in trimmed or name == "alternatives":
                continue
            limit = next(
                (
                    getattr(item, "max_length", None)
                    for item in info.metadata
                    if getattr(item, "max_length", None) is not None
                ),
                None,
            )
            item = trimmed[name]
            if limit is None:
                continue
            if isinstance(item, str) and len(item) > limit:
                trimmed[name] = item[: max(0, limit - 3)].rstrip() + "..."
            elif isinstance(item, list) and len(item) > limit:
                trimmed[name] = item[:limit]
        return trimmed


class SettingsRecommendation(_TrimsOverlongText):
    """Evidence-aware baseline plus controlled one-factor alternatives."""

    baseline: BrainConfig
    rationale: str = Field(min_length=20, max_length=2000)
    evidence_summary: str = Field(min_length=20, max_length=2000)
    evidence_label: Literal["insufficient", "emerging", "established"]
    alternatives: list[BrainConfig] = Field(default_factory=list, max_length=2)

    @model_validator(mode="after")
    def validate_controlled_alternatives(self) -> "SettingsRecommendation":
        baseline_structure = structural_settings_signature(self.baseline)
        seen = {settings_fingerprint(self.baseline)}
        for alternative in self.alternatives:
            if structural_settings_signature(alternative) != baseline_structure:
                raise ValueError(
                    "setting alternatives must keep instrument type, region, "
                    "universe, delay, test period, and unit handling fixed"
                )
            differences = differing_tunable_settings(self.baseline, alternative)
            if len(differences) != 1:
                raise ValueError(
                    "each setting alternative must change exactly one tunable "
                    "setting for causal attribution"
                )
            fingerprint = settings_fingerprint(alternative)
            if fingerprint in seen:
                raise ValueError("setting profiles must be unique")
            seen.add(fingerprint)
        return self


class HypothesisSpec(_TrimsOverlongText):
    id: str = Field(default_factory=lambda: str(uuid4()))
    title: str = Field(min_length=3, max_length=200)
    economic_rationale: str = Field(min_length=20)
    expected_direction: Literal["positive", "negative", "conditional"]
    asset_classes: list[AssetClass] = Field(
        default_factory=lambda: [AssetClass.EQUITIES],
        min_length=1,
        max_length=3,
    )
    research_domains: list[ResearchDomain] = Field(min_length=1, max_length=4)
    mechanisms: list[AlphaMechanism] = Field(min_length=1, max_length=4)
    catalysts: list[ResearchCatalyst] = Field(
        default_factory=lambda: [ResearchCatalyst.NONE],
        min_length=1,
        max_length=4,
    )
    data_concepts: list[str] = Field(min_length=1, max_length=12)
    preferred_categories: list[str] = Field(default_factory=list, max_length=8)
    horizon_days: int = Field(ge=2, le=504)
    expected_turnover: Literal["low", "medium", "high"]
    settings_recommendation: SettingsRecommendation
    falsification_conditions: list[str] = Field(min_length=1, max_length=12)
    novelty_statement: str = Field(min_length=10, max_length=1000)
    classification_version: Literal["1.0"] = "1.0"
    candidate_budget: int = Field(default=10, ge=1, le=50)

    @field_validator("id", mode="before")
    @classmethod
    def normalize_id(cls, value: Any) -> str:
        return canonical_uuid(value)

    @property
    def neutralization(self) -> str:
        """Compatibility accessor for canonical memory and reporting."""

        return self.settings_recommendation.baseline.neutralization


class ExpressionNode(BaseModel):
    """Recursive, typed representation of a FASTEXPR expression."""

    kind: Literal["field", "literal", "operator"]
    field_id: Optional[str] = None
    literal: Optional[float | int | bool | str] = None
    operator: Optional[str] = None
    arguments: list["ExpressionNode"] = Field(default_factory=list)

    @model_validator(mode="after")
    def validate_shape(self) -> "ExpressionNode":
        if self.kind == "field":
            if not self.field_id or self.operator is not None or self.arguments:
                raise ValueError("field nodes require only field_id")
        elif self.kind == "literal":
            if self.literal is None or self.field_id is not None or self.arguments:
                raise ValueError("literal nodes require only literal")
        elif self.kind == "operator":
            if not self.operator or self.field_id is not None:
                raise ValueError("operator nodes require operator and arguments")
        return self


class AlphaCandidate(_TrimsOverlongText):
    id: str = Field(default_factory=lambda: str(uuid4()))
    hypothesis_id: str = ""
    name: str = Field(min_length=3, max_length=200)
    rationale: str = Field(min_length=10)
    expression: ExpressionNode
    settings: BrainConfig = Field(default_factory=BrainConfig)
    settings_role: Literal["baseline", "alternative"]
    settings_rationale: str = Field(min_length=20, max_length=1000)
    parent_candidate_id: Optional[str] = None
    iteration_number: int = Field(default=1, ge=1)
    variation_type: Literal[
        "baseline",
        "refine_promising",
        "replace_failed_proxy",
        "alternative_implementation",
        "confirm_robustness",
        "sign_flip",
    ] = "baseline"
    variation_rationale: str = Field(
        default="Initial implementation of the hypothesis.",
        min_length=10,
        max_length=1000,
    )
    field_ids: list[str] = Field(default_factory=list)
    operator_names: list[str] = Field(default_factory=list)

    @field_validator("id", mode="before")
    @classmethod
    def normalize_id(cls, value: Any) -> str:
        return canonical_uuid(value)

    @field_validator("parent_candidate_id", mode="before")
    @classmethod
    def normalize_parent_id(cls, value: Any) -> Optional[str]:
        if value is None or value == "":
            return None
        try:
            return str(UUID(str(value)))
        except (TypeError, ValueError, AttributeError):
            return None


class ResearchProposal(BaseModel):
    hypothesis: HypothesisSpec
    candidates: list[AlphaCandidate] = Field(min_length=1, max_length=50)

    @model_validator(mode="before")
    @classmethod
    def normalize_provider_ids(cls, value: Any) -> Any:
        if not isinstance(value, dict):
            return value
        payload = dict(value)
        raw_hypothesis = payload.get("hypothesis")
        if not isinstance(raw_hypothesis, dict):
            return payload
        hypothesis = dict(raw_hypothesis)
        hypothesis_id = canonical_uuid(hypothesis.get("id"))
        hypothesis["id"] = hypothesis_id
        payload["hypothesis"] = hypothesis

        normalized_candidates = []
        for raw_candidate in payload.get("candidates") or []:
            if not isinstance(raw_candidate, dict):
                normalized_candidates.append(raw_candidate)
                continue
            candidate = dict(raw_candidate)
            candidate["id"] = canonical_uuid(candidate.get("id"))
            candidate["hypothesis_id"] = hypothesis_id
            normalized_candidates.append(candidate)
        payload["candidates"] = normalized_candidates
        return payload

    @model_validator(mode="after")
    def link_candidates(self) -> "ResearchProposal":
        for candidate in self.candidates:
            candidate.hypothesis_id = self.hypothesis.id
        if len(self.candidates) > self.hypothesis.candidate_budget:
            raise ValueError("candidate count exceeds the hypothesis budget")

        recommendation = self.hypothesis.settings_recommendation
        baseline_fingerprint = settings_fingerprint(recommendation.baseline)
        alternative_fingerprints = {
            settings_fingerprint(settings) for settings in recommendation.alternatives
        }
        baseline_expressions: set[str] = set()
        represented_alternatives: set[str] = set()

        for candidate in self.candidates:
            fingerprint = settings_fingerprint(candidate.settings)
            expression = candidate.expression.model_dump_json()
            if candidate.settings_role == "baseline":
                if fingerprint != baseline_fingerprint:
                    raise ValueError(
                        "baseline candidates must use the recommended baseline settings"
                    )
                baseline_expressions.add(expression)
            else:
                if fingerprint not in alternative_fingerprints:
                    raise ValueError(
                        "alternative candidates must use a declared settings profile"
                    )
                represented_alternatives.add(fingerprint)

        if not baseline_expressions:
            raise ValueError("at least one baseline-settings candidate is required")
        if represented_alternatives != alternative_fingerprints:
            raise ValueError(
                "every declared settings alternative must have a candidate"
            )
        for candidate in self.candidates:
            if (
                candidate.settings_role == "alternative"
                and candidate.expression.model_dump_json() not in baseline_expressions
            ):
                raise ValueError(
                    "each settings alternative must reuse a baseline expression"
                )
        return self


class FieldRecord(BaseModel):
    id: str
    name: str = ""
    description: str = ""
    type: str = "UNKNOWN"
    dataset_id: str
    dataset_name: str
    category: str
    instrument_type: str
    region: str
    universe: str
    delay: int
    user_count: Optional[float] = None
    alpha_count: Optional[float] = None
    coverage: Optional[float] = None
    value_score: Optional[float] = None
    # BRAIN's own per-field tag; None when the cached file predates it.
    underutilized: Optional[bool] = None
    source_file: str = ""


class DatasetRecord(BaseModel):
    id: str
    name: str
    category: str = "Uncategorized"
    description: str = ""
    field_count: Optional[float] = None
    user_count: Optional[float] = None
    alpha_count: Optional[float] = None
    coverage: Optional[float] = None
    value_score: Optional[float] = None


class OperatorRecord(BaseModel):
    name: str
    category: str
    scopes: list[str]
    definitions: list[str]
    description: str
    access_level: Optional[str] = None


class CompiledCandidate(BaseModel):
    candidate: AlphaCandidate
    fastexpr: str
    expression_hash: str
    depth: int
    node_count: int
    dataset_ids: list[str]
    field_ids: list[str]
    operator_names: list[str]
    average_field_user_count: Optional[float] = None
    average_field_alpha_count: Optional[float] = None


class SimulationPolicy(BaseModel):
    max_candidates_per_run: int = Field(default=10, ge=1, le=50)
    max_simulation_requests: int = Field(default=10, ge=1, le=100)
    max_concurrent_simulations: int = Field(default=3, ge=1, le=8)
    max_multi_simulation_size: int = Field(default=10, ge=2, le=10)
    max_expression_depth: int = Field(default=8, ge=1, le=20)
    max_expression_nodes: int = Field(default=40, ge=1, le=200)

    @classmethod
    def from_env(cls, **overrides: Any) -> "SimulationPolicy":
        """Load runtime simulation concurrency with explicit overrides winning."""

        values = dict(overrides)
        loaded_from_env = False
        if "max_concurrent_simulations" not in values:
            raw_value = os.environ.get(
                "ALPHA_MAX_CONCURRENT_SIMULATIONS",
                "",
            ).strip()
            if raw_value:
                loaded_from_env = True
                try:
                    values["max_concurrent_simulations"] = int(raw_value)
                except ValueError as exc:
                    raise ValueError(
                        "ALPHA_MAX_CONCURRENT_SIMULATIONS must be an integer "
                        "between 1 and 8"
                    ) from exc
        try:
            return cls(**values)
        except ValueError as exc:
            if loaded_from_env:
                raise ValueError(
                    "ALPHA_MAX_CONCURRENT_SIMULATIONS must be an integer "
                    "between 1 and 8"
                ) from exc
            raise


class CampaignPolicy(BaseModel):
    batch_size: int = Field(default=8, ge=1, le=50)
    max_rounds: int = Field(default=5, ge=1, le=20)
    max_total_simulations: int = Field(default=40, ge=1, le=500)
    stop_after_stalled_rounds: int = Field(default=2, ge=1, le=10)
    confirmation_rounds: int = Field(default=1, ge=0, le=5)
    minimum_score_improvement: float = Field(default=0.05, ge=0)


class EvaluationThresholds(BaseModel):
    min_sharpe: float = 1.25
    min_fitness: float = 1.0
    min_turnover: float = 0.01
    max_turnover: float = 0.70
    max_self_correlation: float = 0.70
    max_production_correlation: float = 0.70
    # Artefact guards: a data quirk can score well on a handful of stocks or
    # days (one alpha made 97% of its PnL in 10 days holding under one stock).
    min_holdings: int = 20
    max_best_10_day_share: float = 0.50
    min_active_day_share: float = 0.50  # counted from the first trade
    min_active_days: int = 252
    require_no_failed_tests: bool = True


class EvaluationDecision(BaseModel):
    candidate_id: str
    alpha_id: Optional[str] = None
    accepted: bool
    status: RunStatus
    reasons: list[str]
    metrics: dict[str, Any] = Field(default_factory=dict)
    evaluator_version: str = "1.0"
    thresholds: dict[str, Any] = Field(default_factory=dict)


class SimulationOutcome(BaseModel):
    candidate_id: str
    expression_hash: str
    fastexpr: str
    alpha_id: Optional[str] = None
    success: bool
    metrics: dict[str, Any] = Field(default_factory=dict)
    tests: list[dict[str, Any]] = Field(default_factory=list)
    train: dict[str, Any] = Field(default_factory=dict)
    test: dict[str, Any] = Field(default_factory=dict)
    raw_result: dict[str, Any] = Field(default_factory=dict)


class GenerationCounters(BaseModel):
    """Durable totals derived from idempotent simulation/alpha events."""

    total_simulations: int = Field(default=0, ge=0)
    generated_alphas: int = Field(default=0, ge=0)
    research_runs: int = Field(default=0, ge=0)
    last_generated_at: Optional[datetime] = None


class NotificationCheckpoint(BaseModel):
    """Last successfully delivered progress totals for one notification channel."""

    channel: str = Field(min_length=1, max_length=100)
    last_notified_simulations: int = Field(default=0, ge=0)
    last_notified_alphas: int = Field(default=0, ge=0)
    notified_at: datetime
    telegram_message_id: Optional[int] = None


class ResearchRun(BaseModel):
    model_config = ConfigDict(use_enum_values=True)

    id: str = Field(default_factory=lambda: str(uuid4()))
    idea: str
    status: RunStatus = RunStatus.PROPOSED
    model: Optional[str] = None
    hypothesis_id: Optional[str] = None
    campaign_id: Optional[str] = None
    iteration_number: int = Field(default=1, ge=1)
    error: Optional[str] = None
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))


class ResearchReport(BaseModel):
    run: ResearchRun
    proposal: Optional[ResearchProposal] = None
    planning_diagnostics: dict[str, Any] = Field(default_factory=dict)
    report_generated_at: Optional[datetime] = None
    failure_phase: Optional[str] = None
    error_type: Optional[str] = None
    partial: bool = False
    compiled: list[CompiledCandidate] = Field(default_factory=list)
    compile_errors: dict[str, str] = Field(default_factory=dict)
    simulations: list[SimulationOutcome] = Field(default_factory=list)
    simulation_attempts: int = 0
    evaluations: list[EvaluationDecision] = Field(default_factory=list)


class ResearchCampaign(BaseModel):
    model_config = ConfigDict(use_enum_values=True)

    id: str = Field(default_factory=lambda: str(uuid4()))
    idea: str = Field(min_length=3)
    status: CampaignStatus = CampaignStatus.ACTIVE
    root_hypothesis_id: Optional[str] = None
    model: Optional[str] = None
    batch_size: int = Field(default=8, ge=1, le=50)
    max_rounds: int = Field(default=5, ge=1, le=20)
    max_total_simulations: int = Field(default=40, ge=1, le=500)
    stop_after_stalled_rounds: int = Field(default=2, ge=1, le=10)
    confirmation_rounds: int = Field(default=1, ge=0, le=5)
    rounds_completed: int = Field(default=0, ge=0)
    simulations_used: int = Field(default=0, ge=0)
    stalled_rounds: int = Field(default=0, ge=0)
    best_candidate_id: Optional[str] = None
    best_score: Optional[float] = None
    stop_reason: Optional[str] = None
    error: Optional[str] = None
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))


class CampaignReport(BaseModel):
    campaign: ResearchCampaign
    rounds: list[ResearchReport] = Field(default_factory=list)
    planning_failures: list[dict[str, Any]] = Field(default_factory=list)
    current_iteration: int = Field(default=0, ge=0)
    # Which planner writes the rounds: the built-in LLM or a handoff file.
    planner: Literal["auto", "handoff"] = "auto"
    waiting_for_round: bool = False
    # Simulations a started round may have spent before it was interrupted.
    # They are charged to the budget when the campaign is resumed.
    reserved_simulations: int = Field(default=0, ge=0)
    minimum_score_improvement: Optional[float] = None
    # The run configuration, so a resumed campaign keeps its region and so on.
    config: Optional[BrainConfig] = None
    locked_context_fields: list[str] = Field(default_factory=list)
    report_generated_at: Optional[datetime] = None
    failure_phase: Optional[str] = None
    error_type: Optional[str] = None
    partial: bool = False
