"""Manager-agent planning and code-controlled research orchestration."""

from __future__ import annotations

import json
import os
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from .brain import BrainExecutor, DeterministicEvaluator
from .catalog import CatalogService
from .fastexpr import ExpressionValidationError, FastExprCompiler
from .llm import AgentModelConfig
from .models import (
    BrainConfig,
    ResearchProposal,
    ResearchReport,
    ResearchRun,
    RunStatus,
    SimulationPolicy,
    settings_fingerprint,
    structural_settings_signature,
)
from .repository import ResearchRepository
from .progress import ResearchProgressNotifier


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
            continue
    return None


def build_json_proposal_finalizer(model: Any) -> Any:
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
            "UUIDs. ResearchProposal JSON schema:\n"
            + schema
        ),
        model=model,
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
                    "content": (
                        "Finalize now. Do not perform more research and do not "
                        "explain your work. Call submit_research_proposal "
                        "exactly once with the complete proposal supported by "
                        "the research and catalog results already in this "
                        "conversation."
                    ),
                }
            )
            finalizer = build_json_proposal_finalizer(agent.model)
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
            raise RuntimeError(
                "model provider did not submit or return valid "
                "ResearchProposal JSON after a tool-free finalization pass"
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

    def plan_and_run(
        self,
        idea: str,
        *,
        simulate: bool = False,
    ) -> ResearchReport:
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
        return self.execute_proposal(idea, proposal, simulate=simulate)

    def discover_and_run(self, *, simulate: bool = False) -> ResearchReport:
        """Let the planner originate the hypothesis and use it as the run idea."""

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
        return self.execute_proposal(
            research_statement,
            proposal,
            simulate=simulate,
        )

    def execute_proposal(
        self,
        idea: str,
        proposal: ResearchProposal,
        *,
        simulate: bool = False,
    ) -> ResearchReport:
        run = ResearchRun(
            idea=idea,
            model=self.model,
            hypothesis_id=proposal.hypothesis.id,
        )
        report = ResearchReport(run=run, proposal=proposal)
        self.repository.create_run(run)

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

            compiler = FastExprCompiler(
                operators=self.catalog.operators,
                fields=self.catalog.fields,
                policy=self.policy,
            )
            for index, candidate in enumerate(proposal.candidates):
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
                report.compiled.append(compiled)
                self.repository.save_candidate(run.id, compiled)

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
                return report
            if self.catalog.session is None:
                raise RuntimeError("simulation requires an authenticated BRAIN session")

            self._transition(run, RunStatus.SIMULATING)
            executor = BrainExecutor(
                session=self.catalog.session,
                compiler=compiler,
                policy=self.policy,
            )
            report.simulations = executor.simulate(
                [item.candidate for item in report.compiled]
            )
            evaluator = DeterministicEvaluator()
            for outcome in report.simulations:
                self.repository.save_simulation(run.id, outcome)
                decision = evaluator.evaluate(outcome)
                report.evaluations.append(decision)
                self.repository.save_evaluation(run.id, decision)
                self.progress_notifier.maybe_notify()

            self._transition(run, RunStatus.EVALUATED)
            final_status = (
                RunStatus.ACCEPTED
                if any(item.accepted for item in report.evaluations)
                else RunStatus.REJECTED
            )
            self._transition(run, final_status)
            return report
        except Exception as exc:
            run.error = str(exc)
            self._transition(run, RunStatus.FAILED, error=str(exc))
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
