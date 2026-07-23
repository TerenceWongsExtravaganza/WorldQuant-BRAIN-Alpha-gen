"""Manager-agent planning and code-controlled research orchestration."""

from __future__ import annotations

import json
import os
from copy import deepcopy
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from uuid import uuid4

from .brain import BrainExecutor, DeterministicEvaluator
from .catalog import CatalogService
from .fastexpr import ExpressionValidationError, FastExprCompiler
from .llm import AgentModelConfig
from .models import (
    BrainConfig,
    CampaignPolicy,
    CampaignReport,
    CampaignStatus,
    EvaluationDecision,
    HypothesisSpec,
    ResearchCampaign,
    ResearchProposal,
    ResearchReport,
    ResearchRun,
    RunStatus,
    SimulationPolicy,
    settings_fingerprint,
    structural_settings_signature,
)
from .repository import ResearchRepository
from .progress import (
    LiveResearchProgressReporter,
    ResearchProgressNotifier,
)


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

    from agents import Agent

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
        model_settings=model_settings,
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
    ) -> None:
        self.catalog = catalog
        self.repository = repository
        self.config = config
        self.model = (
            model
            or os.environ.get("ALPHA_AGENT_MODEL")
            or os.environ.get("OPENAI_MODEL")
            or "gpt-5-mini"
        )
        self.candidate_budget = candidate_budget

    def plan(self, idea: str | None = None) -> ResearchProposal:
        from agents import Agent, RunConfig, Runner, function_tool

        autonomous = idea is None
        provider = AgentModelConfig.from_env(self.model)
        catalog = self.catalog
        repository = self.repository
        config = self.config
        submitted_proposals: list[ResearchProposal] = []

        @function_tool
        def read_research_lessons() -> str:
            """Read the fixed post-action review and recurring pitfall register."""

            return load_post_action_review()

        @function_tool
        def get_account_setting_options() -> str:
            """Retrieve account-enabled neutralizations for this BRAIN context."""

            records = catalog.get_setting_options(config)
            if not records:
                return json.dumps(
                    {
                        "status": "unavailable_offline",
                        "initial_settings": config.model_dump(mode="json"),
                    }
                )
            return json.dumps(
                {
                    "status": "available",
                    "initial_settings": config.model_dump(mode="json"),
                    **records,
                }
            )

        @function_tool
        def search_datasets(query: str, limit: int = 10) -> str:
            """Search available datasets by economic or data concept."""

            records = catalog.search_datasets(
                query,
                config=config,
                limit=min(max(limit, 1), 20),
            )
            return json.dumps(
                [record.model_dump(mode="json") for record in records]
            )

        @function_tool
        def get_dataset_fields(
            dataset_id: str,
            query: str,
            limit: int = 30,
        ) -> str:
            """Fetch/cache a dataset and search compatible fields within it."""

            catalog.ensure_dataset_fields(dataset_id, config)
            records = catalog.search_fields(
                query,
                config=config,
                dataset_ids=[dataset_id],
                limit=min(max(limit, 1), 50),
            )
            return json.dumps(
                [record.model_dump(mode="json") for record in records]
            )

        @function_tool
        def search_operators(
            query: str,
            categories: list[str],
            limit: int = 20,
        ) -> str:
            """Search exact account-enabled REGULAR FASTEXPR operators."""

            records = catalog.search_operators(
                query,
                scope="REGULAR",
                categories=categories or None,
                limit=min(max(limit, 1), 40),
            )
            return json.dumps(
                [record.model_dump(mode="json") for record in records]
            )

        @function_tool
        def search_prior_research(query: str, limit: int = 10) -> str:
            """Search prior hypotheses and outcomes by meaning and keywords."""

            records = repository.search_research_memory(
                query,
                config=config,
                limit=min(max(limit, 1), 20),
            )
            return json.dumps(records)

        @function_tool
        def get_research_area_scorecards(
            dimension: str = "research_domain",
            limit: int = 20,
        ) -> str:
            """Compare viability, evidence, and crowding by research area."""

            records = repository.get_research_area_scorecards(
                dimension=dimension,
                region=config.region,
                limit=min(max(limit, 1), 40),
            )
            return json.dumps(records)

        @function_tool
        def get_simulation_setting_scorecards(
            context_dimension: str,
            context_term: str,
            setting_dimension: str = "neutralization",
            limit: int = 30,
        ) -> str:
            """Compare setting evidence within a research domain or mechanism."""

            records = repository.get_simulation_setting_scorecards(
                context_dimension=context_dimension,
                context_term=context_term,
                setting_dimension=setting_dimension or None,
                region=config.region,
                limit=min(max(limit, 1), 50),
            )
            return json.dumps(records)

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
        else:
            research_origin_instructions = """
A user supplied the starting research idea. Preserve its economic intent while
turning it into a precise, falsifiable hypothesis. Search prior research for
the core idea and review research_domain scorecards before committing to the
hypothesis.
""".strip()

        instructions = f"""
You are the manager for a hypothesis-first WorldQuant BRAIN alpha research run.
Configuration: {config.model_dump_json()}.
Maximum candidates: {self.candidate_budget}.

{research_origin_instructions}

Before proposing anything, call read_research_lessons and
get_account_setting_options, then perform the research-memory and scorecard
work described above. Apply relevant recurring lessons and use database
results to identify prior overlap, evidence strength, and potentially
underexplored areas. Form exactly one falsifiable economic hypothesis. Once
its likely research domain and mechanism are known, call
get_simulation_setting_scorecards for neutralization and inspect the available
evidence for other tunable settings. Use those results to create an explicit
SettingsRecommendation. Then use the catalog tools to ground the hypothesis in
exact dataset IDs, field IDs, field types, and operator signatures. Never
invent a field, operator, or account setting. Retrieve fields before using
them.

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

Treat the supplied Configuration as the initial settings context. A settings
recommendation must keep instrument_type, region, universe, delay, test_period,
and unit_handling fixed. Choose neutralization, decay, truncation,
pasteurization, nan_handling, and max_trade from evidence when enough comparable
hypotheses exist. If evidence is insufficient, preserve the initial setting
unless a clear mechanism-based rationale justifies a different baseline, and
label the evidence "insufficient". Never claim that an unsupported setting is
historically superior.

The SettingsRecommendation must contain a baseline, evidence label, evidence
summary, and rationale. It may declare at most two controlled alternatives.
Each alternative must change exactly one tunable setting. For every alternative
candidate, include a baseline candidate with the identical expression so the
setting effect is identifiable. Set settings_role and settings_rationale on
every candidate. Do not create a settings sweep.

Return a ResearchProposal. Build every expression as an ExpressionNode tree:
- field: {{"kind":"field","field_id":"exact_id"}}
- literal: {{"kind":"literal","literal":20}}
- operator:
  {{"kind":"operator","operator":"ts_mean","arguments":[...]}}

VECTOR fields must first be wrapped by an available vec_* operator. Use only
REGULAR-scope operators returned by search_operators. MATRIX fields are already
scalar matrices and must not be wrapped in vec_* operators. Check every
retrieved field's exact type before building its expression. Prefer
economically distinct candidates rather than parameter sweeps. Keep expression
depth modest. Each candidate must explain its rationale. Leave hypothesis_id
blank on candidates; code will link it. Omit hypothesis and candidate ID fields
so code can assign UUIDs; never invent placeholder IDs such as hyp-001. Include
explicit falsification conditions.
There is no alpha-submission tool and passing candidates still require human
review.
""".strip()

        tools = [
            read_research_lessons,
            get_account_setting_options,
            search_prior_research,
            get_research_area_scorecards,
            get_simulation_setting_scorecards,
            search_datasets,
            get_dataset_fields,
            search_operators,
        ]
        output_type: type[ResearchProposal] | None = ResearchProposal
        tool_use_behavior = "run_llm_again"
        if not provider.structured_outputs_enabled:
            instructions += (
                "\n\nThis provider does not support response_format. After all "
                "research and catalog calls are complete, call "
                "submit_research_proposal exactly once with the complete final "
                "ResearchProposal. Do not return the proposal as plain text."
            )
            tools.append(submit_research_proposal)
            output_type = None
            tool_use_behavior = {
                "stop_at_tool_names": ["submit_research_proposal"]
            }

        agent = Agent(
            name="Alpha Research Manager",
            instructions=instructions,
            model=provider.build_model(),
            model_settings=provider.build_model_settings(),
            tools=tools,
            output_type=output_type,
            tool_use_behavior=tool_use_behavior,
        )
        result = Runner.run_sync(
            agent,
            input=idea or AUTONOMOUS_DISCOVERY_PROMPT,
            max_turns=20,
            run_config=RunConfig(
                tracing_disabled=not provider.tracing_enabled,
            ),
        )
        if submitted_proposals:
            return submitted_proposals[-1]
        if not provider.structured_outputs_enabled:
            recovered = proposal_from_unstructured_output(result.final_output)
            if recovered is not None:
                return recovered

            finalization_input = result.to_input_list()
            finalization_input.append(
                {
                    "role": "user",
                    "content": JSON_PROPOSAL_FINALIZATION_REQUEST,
                }
            )
            finalizer = build_json_proposal_finalizer(
                agent.model,
                provider.build_model_settings(json_output=True),
                candidate_limit=min(self.candidate_budget, 4),
            )
            finalization_result = Runner.run_sync(
                finalizer,
                input=finalization_input,
                max_turns=1,
                run_config=RunConfig(
                    tracing_disabled=not provider.tracing_enabled,
                ),
            )
            if submitted_proposals:
                return submitted_proposals[-1]
            recovered = proposal_from_unstructured_output(
                finalization_result.final_output
            )
            if recovered is not None:
                return recovered

            # Retry from the original research transcript. Carrying the
            # malformed completion forward makes compatible providers repeat
            # or continue the same truncated JSON.
            correction_input = result.to_input_list()
            correction_input.append(
                {
                    "role": "user",
                    "content": JSON_PROPOSAL_CORRECTION_REQUEST,
                }
            )
            correction_result = Runner.run_sync(
                finalizer,
                input=correction_input,
                max_turns=1,
                run_config=RunConfig(
                    tracing_disabled=not provider.tracing_enabled,
                ),
            )
            recovered = proposal_from_unstructured_output(
                correction_result.final_output
            )
            if recovered is not None:
                return recovered
            raise RuntimeError(
                "model provider did not submit or return valid "
                "ResearchProposal JSON after two tool-free finalization "
                "attempts. Last provider output: "
                + _output_preview(correction_result.final_output)
                + ". Diagnostic: "
                + _proposal_output_diagnostic(correction_result.final_output)
            )
        output = result.final_output
        if isinstance(output, ResearchProposal):
            return output
        return ResearchProposal.model_validate(output)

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
    ) -> None:
        self.catalog = catalog
        self.repository = repository
        self.config = config or BrainConfig()
        self.policy = policy or SimulationPolicy()
        self.model = model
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

    def plan_and_run(
        self,
        idea: str,
        *,
        simulate: bool = False,
    ) -> ResearchReport:
        owns_progress = not self.live_progress.active
        if owns_progress:
            self.live_progress.start(
                idea,
                detail="Creating and grounding the hypothesis",
            )
        try:
            planner = AlphaResearchPlanner(
                self.catalog,
                self.repository,
                config=self.config,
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
            if owns_progress:
                self.live_progress.complete(
                    self._completion_detail(report)
                )
            return report
        except Exception as exc:
            if owns_progress:
                self.live_progress.fail(str(exc))
            raise

    def discover_and_run(self, *, simulate: bool = False) -> ResearchReport:
        """Let the planner originate the hypothesis and use it as the run idea."""

        owns_progress = not self.live_progress.active
        if owns_progress:
            self.live_progress.start(
                "Autonomous hypothesis discovery",
                detail="Selecting and grounding a research hypothesis",
            )
        try:
            planner = AlphaResearchPlanner(
                self.catalog,
                self.repository,
                config=self.config,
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
            if owns_progress:
                self.live_progress.complete(
                    self._completion_detail(report)
                )
            return report
        except Exception as exc:
            if owns_progress:
                self.live_progress.fail(str(exc))
            raise

    def run_campaign(
        self,
        idea: str | None,
        *,
        simulate: bool = True,
        campaign_policy: CampaignPolicy | None = None,
    ) -> CampaignReport:
        """Iteratively test controlled implementations of one hypothesis.

        When ``idea`` is ``None``, the planner discovers the root hypothesis
        autonomously before the normal campaign refinement loop begins.
        """

        if not simulate:
            raise ValueError(
                "campaigns require --simulate because later rounds depend "
                "on measured BRAIN outcomes"
            )
        autonomous = idea is None
        campaign_idea = idea or "Autonomous hypothesis discovery campaign"
        policy = campaign_policy or CampaignPolicy(
            batch_size=self.policy.max_candidates_per_run
        )
        campaign = ResearchCampaign(
            idea=campaign_idea,
            model=self.model,
            batch_size=policy.batch_size,
            max_rounds=policy.max_rounds,
            max_total_simulations=policy.max_total_simulations,
            stop_after_stalled_rounds=policy.stop_after_stalled_rounds,
            confirmation_rounds=policy.confirmation_rounds,
        )
        self.repository.create_campaign(campaign)
        campaign_report = CampaignReport(campaign=campaign)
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
        root_hypothesis: HypothesisSpec | None = None
        seen_expression_hashes: set[str] = set()
        campaign_candidate_ids: set[str] = set()
        best_candidate_id: str | None = None
        best_score: float | None = None
        accepted_round: int | None = None

        try:
            for iteration in range(1, policy.max_rounds + 1):
                remaining = (
                    policy.max_total_simulations - campaign.simulations_used
                )
                if remaining <= 0:
                    campaign.status = CampaignStatus.BUDGET_EXHAUSTED
                    campaign.stop_reason = "total simulation budget exhausted"
                    break
                batch_size = min(policy.batch_size, remaining)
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
                planner = AlphaResearchPlanner(
                    self.catalog,
                    self.repository,
                    config=self.config,
                    model=self.model,
                    candidate_budget=batch_size,
                )
                if iteration == 1 and autonomous:
                    planned_proposal = planner.plan_autonomously()
                else:
                    planning_input = (
                        campaign_idea
                        if iteration == 1
                        else self._campaign_iteration_prompt(
                            campaign_report,
                            root_hypothesis,
                            batch_size=batch_size,
                            best_candidate_id=best_candidate_id,
                            seen_expression_hashes=seen_expression_hashes,
                        )
                    )
                    planned_proposal = planner.plan(planning_input)
                proposal = constrain_planner_proposal(
                    planned_proposal,
                    batch_size,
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
                        batch_size=batch_size,
                    )
                else:
                    proposal = self._prepare_campaign_proposal(
                        proposal,
                        root_hypothesis,
                        iteration=iteration,
                        batch_size=batch_size,
                        default_parent_id=best_candidate_id,
                        valid_parent_ids=campaign_candidate_ids,
                    )
                    proposal = self._inject_negative_sharpe_sign_flip(
                        proposal,
                        campaign_report,
                        iteration=iteration,
                        batch_size=batch_size,
                    )

                report = self.execute_proposal(
                    campaign_idea,
                    proposal,
                    simulate=True,
                    campaign_id=campaign.id,
                    iteration_number=iteration,
                    excluded_expression_hashes=seen_expression_hashes,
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
                campaign.simulations_used += len(report.compiled)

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
            self._touch_campaign(campaign)
            if owns_progress:
                self.live_progress.complete(
                    f"Campaign {campaign.status}: "
                    f"{campaign.rounds_completed} rounds, "
                    f"{campaign.simulations_used} simulations"
                )
            return campaign_report
        except Exception as exc:
            campaign.status = CampaignStatus.FAILED
            campaign.error = str(exc)
            campaign.stop_reason = "campaign execution failed"
            self._touch_campaign(campaign)
            if owns_progress:
                self.live_progress.fail(str(exc))
            raise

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
    ) -> str:
        evidence = []
        for report in campaign_report.rounds:
            candidates = {
                item.id: item.model_dump(mode="json")
                for item in (report.proposal.candidates if report.proposal else [])
            }
            evidence.append(
                {
                    "iteration": report.run.iteration_number,
                    "candidates": candidates,
                    "evaluations": [
                        item.model_dump(mode="json")
                        for item in report.evaluations
                    ],
                    "compile_errors": report.compile_errors,
                }
            )
        return (
            "Continue the existing hypothesis campaign. Do not originate a "
            "different economic hypothesis or relabel it after seeing results. "
            "Generate exactly "
            f"{batch_size} controlled, economically distinct implementations "
            "that respond to the evidence below. Prefer alternative fields or "
            "datasets measuring the same concept, alternative signal "
            "construction, or one-factor robustness checks. Do not perform a "
            "parameter sweep. Set parent_candidate_id when refining a prior "
            "candidate, and set variation_type and variation_rationale on every "
            "candidate. Never repeat a prior expression.\n\n"
            "Root hypothesis:\n"
            + json.dumps(
                root_hypothesis.model_dump(mode="json")
                if root_hypothesis
                else {},
                allow_nan=False,
            )
            + "\n\nBest candidate ID:\n"
            + str(best_candidate_id)
            + "\n\nPrior campaign evidence:\n"
            + json.dumps(evidence, allow_nan=False)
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
                    and sharpe < -1.25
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
                        "below -1.25, providing evidence that its implementation "
                        "orientation is reversed."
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
                    f"Sharpe {sharpe:.4f} is below -1.25, so invert the full "
                    "signal and preserve all other implementation choices."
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
                    f"{sharpe:.4f} below -1.25."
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

    def _touch_campaign(self, campaign: ResearchCampaign) -> None:
        campaign.updated_at = datetime.now(timezone.utc)
        self.repository.update_campaign(campaign)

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
    ) -> ResearchReport:
        run = ResearchRun(
            idea=idea,
            model=self.model,
            hypothesis_id=proposal.hypothesis.id,
            campaign_id=campaign_id,
            iteration_number=iteration_number,
        )
        report = ResearchReport(run=run, proposal=proposal)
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
            if len(proposal.candidates) > self.policy.max_candidates_per_run:
                raise ValueError(
                    f"proposal has {len(proposal.candidates)} candidates; policy allows "
                    f"{self.policy.max_candidates_per_run}"
                )
            recommendation = proposal.hypothesis.settings_recommendation
            if structural_settings_signature(
                recommendation.baseline
            ) != structural_settings_signature(self.config):
                raise ValueError(
                    "recommended settings must keep instrument type, region, "
                    "universe, delay, test period, and unit handling aligned "
                    "with the run configuration"
                )
            account_options = self.catalog.get_setting_options(self.config)
            allowed_neutralizations = set(
                account_options.get("neutralization", [])
            )
            if allowed_neutralizations:
                requested_neutralizations = {
                    recommendation.baseline.neutralization,
                    *(
                        settings.neutralization
                        for settings in recommendation.alternatives
                    ),
                }
                unsupported = requested_neutralizations - allowed_neutralizations
                if unsupported:
                    raise ValueError(
                        "unsupported account neutralization settings: "
                        + ", ".join(sorted(unsupported))
                    )
            self.repository.save_hypothesis(
                run.id,
                proposal.hypothesis,
                self.config,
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
            for index, candidate in enumerate(proposal.candidates):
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
