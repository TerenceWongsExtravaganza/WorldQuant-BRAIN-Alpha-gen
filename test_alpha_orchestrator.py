import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock, patch
from uuid import UUID

import pandas as pd
from agents.agent_output import AgentOutputSchema

from alpha_orchestrator.brain import (
    DeterministicEvaluator,
    SimulationBudget,
    SimulationBudgetExceeded,
    _json_safe,
)
from alpha_orchestrator.catalog import (
    CatalogService,
    _normalized_setting_constraints,
)
from alpha_orchestrator.env import load_dotenv
from alpha_orchestrator.fastexpr import (
    ExpressionValidationError,
    FastExprCompiler,
)
from alpha_orchestrator.manager import (
    AlphaResearchOrchestrator,
    CANDIDATE_DIVERSITY_INSTRUCTIONS,
    JSON_PROPOSAL_CORRECTION_REQUEST,
    JSON_PROPOSAL_FINALIZATION_REQUEST,
    PlannerLimits,
    PlanningEvidenceLedger,
    PlanningExhaustedError,
    _planning_memory_query,
    _validate_simulation_settings,
    build_json_proposal_finalizer,
    constrain_planner_proposal,
    load_post_action_review,
    proposal_from_unstructured_output,
)
from alpha_orchestrator.models import (
    AlphaCandidate,
    BrainConfig,
    CampaignPolicy,
    CampaignStatus,
    EvaluationDecision,
    ExpressionNode,
    HypothesisSpec,
    ResearchProposal,
    ResearchReport,
    ResearchRun,
    RunStatus,
    SettingsRecommendation,
    SimulationOutcome,
    SimulationPolicy,
)
from alpha_orchestrator.repository import JsonlRepository


def field(field_id: str) -> ExpressionNode:
    return ExpressionNode(kind="field", field_id=field_id)


def literal(value) -> ExpressionNode:
    return ExpressionNode(kind="literal", literal=value)


def operator(name: str, *arguments: ExpressionNode) -> ExpressionNode:
    return ExpressionNode(
        kind="operator",
        operator=name,
        arguments=list(arguments),
    )


class AlphaOrchestratorTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalog = CatalogService()
        cls.compiler = FastExprCompiler(
            operators=cls.catalog.operators,
            fields=cls.catalog.fields,
        )

    def candidate(self, expression: ExpressionNode) -> AlphaCandidate:
        return AlphaCandidate(
            hypothesis_id="hypothesis-1",
            name="News sentiment normalization",
            rationale="Normalize aggregate news sentiment over one month.",
            expression=expression,
            settings_role="baseline",
            settings_rationale=(
                "Use the declared baseline settings for this compiler test."
            ),
        )

    def test_live_catalog_snapshot_is_parseable(self):
        self.assertGreaterEqual(len(self.catalog.operators), 80)
        self.assertGreaterEqual(len(self.catalog.fields), 100)
        self.assertIn("news18", {dataset.id for dataset in self.catalog.datasets})

    def test_simulation_schema_normalizes_choices_and_numeric_limits(self):
        constraints = _normalized_setting_constraints(
            {
                "decay": {
                    "label": "Decay",
                    "type": "integer",
                    "min_value": 0,
                    "maxValue": 50,
                    "step": 1,
                },
                "pasteurization": {
                    "label": "Pasteurization",
                    "type": "choice",
                    "choices": [
                        {"label": "On", "value": "ON"},
                        {"label": "Off", "value": "OFF"},
                    ],
                },
            }
        )

        self.assertEqual(constraints["decay"]["minimum"], 0)
        self.assertEqual(constraints["decay"]["maximum"], 50)
        self.assertEqual(
            constraints["pasteurization"]["choices"],
            ["ON", "OFF"],
        )

    def test_catalog_pulls_complete_account_setting_space(self):
        schema = {
            "decay": {
                "label": "Decay",
                "type": "integer",
                "min": 0,
                "max": 30,
            }
        }
        frame = pd.DataFrame(
            [
                {
                    "InstrumentType": "EQUITY",
                    "Region": "USA",
                    "Delay": 1,
                    "Universe": ["TOP3000"],
                    "Neutralization": ["INDUSTRY", "MARKET"],
                },
                {
                    "InstrumentType": "EQUITY",
                    "Region": "EUR",
                    "Delay": 1,
                    "Universe": ["TOP2500"],
                    "Neutralization": ["SECTOR"],
                },
            ]
        )
        catalog = CatalogService(session=Mock())

        with (
            patch(
                "ace_lib.get_simulation_setting_schema",
                return_value=schema,
            ) as get_schema,
            patch(
                "ace_lib.get_instrument_type_region_delay",
                return_value=frame,
            ) as get_contexts,
        ):
            options = catalog.get_setting_options(BrainConfig())

        get_schema.assert_called_once()
        get_contexts.assert_called_once_with(
            catalog.session,
            settings_options=schema,
        )
        self.assertEqual(len(options["contexts"]), 2)
        self.assertEqual(options["constraints"]["decay"]["maximum"], 30)
        self.assertEqual(options["neutralization"], ["INDUSTRY", "MARKET"])

    def test_account_settings_validate_context_choices_and_ranges(self):
        options = {
            "contexts": [
                {
                    "instrument_type": "EQUITY",
                    "region": "EUR",
                    "delay": 1,
                    "universes": ["TOP2500"],
                    "neutralizations": ["MARKET", "SECTOR"],
                }
            ],
            "constraints": {
                "decay": {"minimum": 0, "maximum": 20},
                "truncation": {"minimum": 0.0, "maximum": 0.1},
                "pasteurization": {"choices": ["ON", "OFF"]},
            },
        }
        selected = BrainConfig(
            region="EUR",
            universe="TOP2500",
            neutralization="SECTOR",
            decay=10,
            truncation=0.05,
        )

        _validate_simulation_settings(
            selected,
            options,
            fallback_config=BrainConfig(),
        )

        with self.assertRaisesRegex(ValueError, "unsupported universe"):
            _validate_simulation_settings(
                selected.model_copy(update={"universe": "TOP3000"}),
                options,
                fallback_config=BrainConfig(),
            )
        with self.assertRaisesRegex(ValueError, "exceeds the account maximum"):
            _validate_simulation_settings(
                selected.model_copy(update={"decay": 30}),
                options,
                fallback_config=BrainConfig(),
            )

    def test_offline_settings_keep_initial_structural_context(self):
        with self.assertRaisesRegex(ValueError, "contexts are unavailable"):
            _validate_simulation_settings(
                BrainConfig(region="EUR"),
                {},
                fallback_config=BrainConfig(),
            )

    def test_compiler_accepts_vector_aggregation(self):
        candidate = self.candidate(
            operator(
                "ts_zscore",
                operator("vec_avg", field("nws18_qep")),
                literal(20),
            )
        )

        compiled = self.compiler.compile(candidate)

        self.assertEqual(
            compiled.fastexpr,
            "ts_zscore(vec_avg(nws18_qep), 20)",
        )
        self.assertEqual(compiled.field_ids, ["nws18_qep"])
        self.assertEqual(compiled.dataset_ids, ["news18"])
        self.assertEqual(compiled.operator_names, ["ts_zscore", "vec_avg"])

    def test_compiler_rejects_raw_vector_in_scalar_operator(self):
        candidate = self.candidate(
            operator("ts_mean", field("nws18_qep"), literal(20))
        )

        with self.assertRaisesRegex(ExpressionValidationError, "raw VECTOR"):
            self.compiler.compile(candidate)

    def test_repair_removes_vec_avg_around_matrix_field(self):
        candidate = self.candidate(
            operator(
                "ts_zscore",
                operator("vec_avg", field("preferred_earnings_revision_component_short")),
                literal(20),
            )
        )

        repaired, repairs = self.compiler.repair_redundant_vector_reducers(
            candidate
        )
        compiled = self.compiler.compile(repaired)

        self.assertEqual(
            compiled.fastexpr,
            "ts_zscore(preferred_earnings_revision_component_short, 20)",
        )
        self.assertEqual(len(repairs), 1)
        self.assertIn("MATRIX field", repairs[0])

    def test_repair_preserves_vec_avg_around_vector_field(self):
        candidate = self.candidate(
            operator(
                "ts_zscore",
                operator("vec_avg", field("nws18_qep")),
                literal(20),
            )
        )

        repaired, repairs = self.compiler.repair_redundant_vector_reducers(
            candidate
        )

        self.assertIs(repaired, candidate)
        self.assertEqual(repairs, [])

    def test_compiler_rejects_unknown_operator(self):
        candidate = self.candidate(operator("invented_operator", literal(1)))
        with self.assertRaisesRegex(ExpressionValidationError, "not available"):
            self.compiler.compile(candidate)

    def test_simulation_budget_is_enforced(self):
        budget = SimulationBudget(
            SimulationPolicy(
                max_candidates_per_run=3,
                max_simulation_requests=2,
                max_multi_simulation_size=2,
            )
        )
        budget.reserve(2)
        with self.assertRaises(SimulationBudgetExceeded):
            budget.reserve(2)

    def test_simulation_concurrency_loads_from_environment(self):
        with patch.dict(
            os.environ,
            {"ALPHA_MAX_CONCURRENT_SIMULATIONS": "6"},
            clear=True,
        ):
            policy = SimulationPolicy.from_env()

        self.assertEqual(policy.max_concurrent_simulations, 6)

    def test_invalid_simulation_concurrency_environment_is_rejected(self):
        for value in ("many", "0", "9"):
            with self.subTest(value=value), patch.dict(
                os.environ,
                {"ALPHA_MAX_CONCURRENT_SIMULATIONS": value},
                clear=True,
            ):
                with self.assertRaisesRegex(
                    ValueError,
                    "ALPHA_MAX_CONCURRENT_SIMULATIONS",
                ):
                    SimulationPolicy.from_env()

    def test_explicit_simulation_concurrency_overrides_environment(self):
        with patch.dict(
            os.environ,
            {"ALPHA_MAX_CONCURRENT_SIMULATIONS": "6"},
            clear=True,
        ):
            policy = SimulationPolicy.from_env(
                max_concurrent_simulations=2,
            )

        self.assertEqual(policy.max_concurrent_simulations, 2)

    def test_json_safe_replaces_dataframe_non_finite_values(self):
        import pandas as pd

        value = pd.DataFrame(
            [
                {
                    "finite": 1.5,
                    "missing": float("nan"),
                    "infinite": float("inf"),
                }
            ]
        )

        sanitized = _json_safe(value)

        self.assertEqual(
            sanitized,
            [{"finite": 1.5, "missing": None, "infinite": None}],
        )
        json.dumps(sanitized, allow_nan=False)

    def test_evaluator_rejects_failed_metrics(self):
        outcome = SimulationOutcome(
            candidate_id="candidate-1",
            expression_hash="hash",
            fastexpr="rank(close)",
            alpha_id="alpha-1",
            success=True,
            metrics={"sharpe": 0.5, "fitness": 0.2, "turnover": 0.1},
            tests=[{"name": "LOW_SHARPE", "result": "FAIL"}],
        )
        decision = DeterministicEvaluator().evaluate(outcome)
        self.assertFalse(decision.accepted)
        self.assertEqual(decision.status, RunStatus.REJECTED)
        self.assertTrue(any("Sharpe" in reason for reason in decision.reasons))

    def test_execute_proposal_without_simulation_persists_events(self):
        hypothesis = HypothesisSpec(
            title="News overreaction",
            economic_rationale=(
                "Investors may temporarily overreact to unusually negative news."
            ),
            expected_direction="negative",
            research_domains=["news_sentiment"],
            mechanisms=["mean_reversion"],
            catalysts=["news_event"],
            data_concepts=["news sentiment"],
            horizon_days=20,
            expected_turnover="medium",
            settings_recommendation=SettingsRecommendation(
                baseline=BrainConfig(),
                rationale=(
                    "Industry neutralization is the initial mechanism-aligned "
                    "baseline for the local orchestration test."
                ),
                evidence_summary=(
                    "The local JSONL repository has no comparable settings "
                    "history, so evidence is insufficient."
                ),
                evidence_label="insufficient",
            ),
            falsification_conditions=["Weak performance outside one year"],
            novelty_statement=(
                "No prior research comparison is available in the local test."
            ),
            candidate_budget=2,
        )
        candidate = self.candidate(
            operator(
                "ts_zscore",
                operator("vec_avg", field("nws18_qep")),
                literal(20),
            )
        )
        candidate.hypothesis_id = hypothesis.id
        proposal = ResearchProposal(
            hypothesis=hypothesis,
            candidates=[candidate],
        )

        with tempfile.TemporaryDirectory() as directory:
            repository = JsonlRepository(Path(directory) / "events.jsonl")
            orchestrator = AlphaResearchOrchestrator(
                catalog=self.catalog,
                repository=repository,
            )
            report = orchestrator.execute_proposal(
                "Test news overreaction",
                proposal,
                simulate=False,
            )
            lines = (Path(directory) / "events.jsonl").read_text().splitlines()

        self.assertEqual(report.run.status, RunStatus.VALIDATED)
        self.assertEqual(len(report.compiled), 1)
        self.assertTrue(any('"candidate.saved"' in line for line in lines))

    def test_campaign_duplicate_expression_is_skipped(self):
        hypothesis = HypothesisSpec(
            title="Duplicate campaign implementation",
            economic_rationale=(
                "Repeatedly simulating the same expression and settings would "
                "consume budget without adding evidence."
            ),
            expected_direction="conditional",
            research_domains=["technical"],
            mechanisms=["mean_reversion"],
            data_concepts=["price reversal"],
            horizon_days=20,
            expected_turnover="medium",
            settings_recommendation=SettingsRecommendation(
                baseline=BrainConfig(),
                rationale=(
                    "Keep the initial settings fixed for duplicate detection."
                ),
                evidence_summary=(
                    "This fixture tests deterministic campaign identity."
                ),
                evidence_label="insufficient",
            ),
            falsification_conditions=["The implementation adds no new test"],
            novelty_statement="The duplicate is intentionally not novel.",
            candidate_budget=1,
        )
        candidate = self.candidate(
            operator(
                "ts_zscore",
                operator("vec_avg", field("nws18_qep")),
                literal(20),
            )
        )
        proposal = ResearchProposal(
            hypothesis=hypothesis,
            candidates=[candidate],
        )
        expression_hash = self.compiler.compile(candidate).expression_hash

        with tempfile.TemporaryDirectory() as directory:
            events = Path(directory) / "events.jsonl"
            orchestrator = AlphaResearchOrchestrator(
                catalog=self.catalog,
                repository=JsonlRepository(events),
            )
            with self.assertRaisesRegex(
                ExpressionValidationError,
                "already tested",
            ):
                orchestrator.execute_proposal(
                    "Reject a repeated implementation",
                    proposal,
                    campaign_id="ff77cdea-ec3d-4e14-bf3c-b015c7f673f2",
                    iteration_number=2,
                    excluded_expression_hashes={expression_hash},
                )
            lines = events.read_text(encoding="utf-8").splitlines()

        self.assertTrue(
            any('"candidate.duplicate_skipped"' in line for line in lines)
        )

    def test_within_run_duplicate_is_skipped_before_persistence(self):
        hypothesis = HypothesisSpec(
            title="Deduplicate identical implementations within one round",
            economic_rationale=(
                "Repeated expression and settings pairs add no information "
                "and must not consume persistence or simulation budget."
            ),
            expected_direction="conditional",
            research_domains=["technical"],
            mechanisms=["mean_reversion"],
            data_concepts=["news reversal"],
            horizon_days=20,
            expected_turnover="medium",
            settings_recommendation=SettingsRecommendation(
                baseline=BrainConfig(),
                rationale=(
                    "Keep one baseline settings profile for identity testing."
                ),
                evidence_summary=(
                    "This fixture isolates exact within-round duplication."
                ),
                evidence_label="insufficient",
            ),
            falsification_conditions=["No unique candidate survives"],
            novelty_statement="This fixture tests within-run identity only.",
            candidate_budget=2,
        )
        expression = operator(
            "ts_zscore",
            operator("vec_avg", field("nws18_qep")),
            literal(20),
        )
        proposal = ResearchProposal(
            hypothesis=hypothesis,
            candidates=[
                self.candidate(expression),
                self.candidate(expression.model_copy(deep=True)),
            ],
        )

        with tempfile.TemporaryDirectory() as directory:
            events = Path(directory) / "events.jsonl"
            orchestrator = AlphaResearchOrchestrator(
                catalog=self.catalog,
                repository=JsonlRepository(events),
            )
            report = orchestrator.execute_proposal(
                "Deduplicate one planning round",
                proposal,
                simulate=False,
            )
            lines = events.read_text(encoding="utf-8").splitlines()

        self.assertEqual(report.run.status, RunStatus.VALIDATED)
        self.assertEqual(len(report.compiled), 1)
        self.assertEqual(len(report.compile_errors), 1)
        self.assertEqual(
            sum('"candidate.saved"' in line for line in lines),
            1,
        )
        self.assertTrue(
            any(
                '"candidate.duplicate_skipped"' in line
                and '"scope": "run"' in line
                for line in lines
            )
        )

    def test_failed_execution_retains_partial_report(self):
        hypothesis = HypothesisSpec(
            title="Invalid expression still produces a failure report",
            economic_rationale=(
                "This fixture verifies that deterministic compilation failures "
                "retain their partial lifecycle state."
            ),
            expected_direction="conditional",
            research_domains=["technical"],
            mechanisms=["mean_reversion"],
            data_concepts=["invalid fixture"],
            horizon_days=20,
            expected_turnover="medium",
            settings_recommendation=SettingsRecommendation(
                baseline=BrainConfig(),
                rationale="Preserve the fixture baseline settings.",
                evidence_summary="No historical evidence is needed.",
                evidence_label="insufficient",
            ),
            falsification_conditions=["The expression cannot be compiled"],
            novelty_statement="This is a failure-reporting fixture.",
            candidate_budget=1,
        )
        proposal = ResearchProposal(
            hypothesis=hypothesis,
            candidates=[
                self.candidate(
                    operator("operator_that_does_not_exist", field("close"))
                )
            ],
        )
        orchestrator = AlphaResearchOrchestrator(
            catalog=self.catalog,
            repository=Mock(),
        )

        with self.assertRaisesRegex(
            ExpressionValidationError,
            "no candidate passed",
        ):
            orchestrator.execute_proposal(
                hypothesis.title,
                proposal,
                simulate=False,
            )

        report = orchestrator.last_report
        self.assertIsNotNone(report)
        self.assertEqual(report.run.status, RunStatus.FAILED)
        self.assertTrue(report.run.error)
        self.assertEqual(report.failure_phase, "compiling")
        self.assertEqual(
            report.error_type,
            "ExpressionValidationError",
        )
        self.assertTrue(report.partial)
        self.assertEqual(len(report.compile_errors), 1)

    def test_failed_planning_creates_reportable_run_state(self):
        repository = Mock()
        orchestrator = AlphaResearchOrchestrator(
            catalog=self.catalog,
            repository=repository,
        )

        with (
            patch(
                "alpha_orchestrator.manager.AlphaResearchPlanner.plan",
                side_effect=RuntimeError("fixture planning failure"),
            ),
            self.assertRaisesRegex(RuntimeError, "fixture planning failure"),
        ):
            orchestrator.plan_and_run(
                "Test planning failure reporting",
                simulate=False,
            )

        report = orchestrator.last_report
        self.assertIsNotNone(report)
        self.assertEqual(report.run.status, RunStatus.FAILED)
        self.assertEqual(report.failure_phase, "planning")
        self.assertEqual(report.error_type, "RuntimeError")
        self.assertTrue(report.partial)

    def test_diversity_prompt_reuses_baselines_and_audits_hash_identity(self):
        self.assertIn(
            "Use exactly one baseline candidate for each expression",
            CANDIDATE_DIVERSITY_INSTRUCTIONS,
        )
        self.assertIn(
            "Candidate identity is the compiled FASTEXPR",
            CANDIDATE_DIVERSITY_INSTRUCTIONS,
        )
        self.assertIn(
            "Different names, rationales, parent IDs, or variation labels",
            CANDIDATE_DIVERSITY_INSTRUCTIONS,
        )

    def test_autonomous_discovery_uses_generated_title_as_run_idea(self):
        hypothesis = HypothesisSpec(
            title="Relative earnings revisions predict subsequent returns",
            economic_rationale=(
                "Analyst revisions may diffuse slowly after controlling for "
                "industry-wide changes in expectations."
            ),
            expected_direction="positive",
            research_domains=["estimates"],
            mechanisms=["information_diffusion"],
            catalysts=["analyst_revision"],
            data_concepts=["analyst estimate revisions"],
            horizon_days=20,
            expected_turnover="medium",
            settings_recommendation=SettingsRecommendation(
                baseline=BrainConfig(),
                rationale=(
                    "Preserve the initial industry-neutral baseline while "
                    "historical setting evidence remains insufficient."
                ),
                evidence_summary=(
                    "No comparable evaluated hypotheses exist in this unit test."
                ),
                evidence_label="insufficient",
            ),
            falsification_conditions=["The effect is unstable out of sample"],
            novelty_statement="No comparable research exists in this unit test.",
            candidate_budget=1,
        )
        candidate = self.candidate(
            operator(
                "ts_zscore",
                operator("vec_avg", field("nws18_qep")),
                literal(20),
            )
        )
        proposal = ResearchProposal(
            hypothesis=hypothesis,
            candidates=[candidate],
        )

        orchestrator = AlphaResearchOrchestrator(
            catalog=self.catalog,
            repository=Mock(),
        )
        expected_report = ResearchReport(
            run=ResearchRun(
                idea=hypothesis.title,
                hypothesis_id=hypothesis.id,
            ),
            proposal=proposal,
        )
        orchestrator.execute_proposal = Mock(return_value=expected_report)

        with patch(
            "alpha_orchestrator.manager.AlphaResearchPlanner.plan_autonomously",
            return_value=proposal,
        ):
            report = orchestrator.discover_and_run(simulate=False)

        self.assertIs(report, expected_report)
        orchestrator.execute_proposal.assert_called_once_with(
            hypothesis.title,
            proposal,
            simulate=False,
        )

    def test_campaign_discover_originates_and_adopts_root_hypothesis(self):
        hypothesis = HypothesisSpec(
            title="Estimate revisions diffuse into medium-term returns",
            economic_rationale=(
                "Analyst estimate changes may be incorporated gradually as "
                "investors update expectations at different speeds."
            ),
            expected_direction="positive",
            research_domains=["estimates"],
            mechanisms=["information_diffusion"],
            catalysts=["analyst_revision"],
            data_concepts=["estimate revisions"],
            horizon_days=20,
            expected_turnover="medium",
            settings_recommendation=SettingsRecommendation(
                baseline=BrainConfig(),
                rationale=(
                    "Use the standard neutralized baseline for the initial "
                    "controlled test."
                ),
                evidence_summary=(
                    "No comparable campaign evidence exists in this fixture."
                ),
                evidence_label="insufficient",
            ),
            falsification_conditions=[
                "The effect does not persist out of sample"
            ],
            novelty_statement=(
                "No matching autonomous campaign exists in this fixture."
            ),
            candidate_budget=1,
        )
        proposal = ResearchProposal(
            hypothesis=hypothesis,
            candidates=[
                self.candidate(
                    operator(
                        "ts_zscore",
                        operator("vec_avg", field("nws18_qep")),
                        literal(20),
                    )
                )
            ],
        )
        repository = Mock()
        orchestrator = AlphaResearchOrchestrator(
            catalog=self.catalog,
            repository=repository,
            policy=SimulationPolicy(max_candidates_per_run=1),
        )

        def execute_round(idea, prepared, **kwargs):
            candidate = prepared.candidates[0]
            return ResearchReport(
                run=ResearchRun(
                    idea=idea,
                    hypothesis_id=prepared.hypothesis.id,
                    campaign_id=kwargs["campaign_id"],
                    iteration_number=kwargs["iteration_number"],
                ),
                proposal=prepared,
                compiled=[self.compiler.compile(candidate)],
            )

        orchestrator.execute_proposal = Mock(side_effect=execute_round)
        with (
            patch(
                "alpha_orchestrator.manager."
                "AlphaResearchPlanner.plan_autonomously",
                return_value=proposal,
            ) as autonomous_planner,
            patch(
                "alpha_orchestrator.manager.AlphaResearchPlanner.plan"
            ) as idea_planner,
        ):
            report = orchestrator.discover_campaign(
                campaign_policy=CampaignPolicy(
                    batch_size=1,
                    max_rounds=1,
                    max_total_simulations=1,
                )
            )

        autonomous_planner.assert_called_once_with()
        idea_planner.assert_not_called()
        self.assertEqual(report.campaign.idea, hypothesis.title)
        self.assertEqual(report.current_iteration, 1)
        self.assertEqual(report.rounds[0].run.idea, hypothesis.title)
        repository.create_campaign.assert_called_once()
        self.assertGreaterEqual(repository.update_campaign.call_count, 1)

    def test_campaign_keeps_hypothesis_and_links_follow_up_candidate(self):
        hypothesis = HypothesisSpec(
            title="News overreaction reverses over the next month",
            economic_rationale=(
                "Investors may overreact to unusually negative company news "
                "before prices normalize over the following month."
            ),
            expected_direction="negative",
            research_domains=["news_sentiment"],
            mechanisms=["mean_reversion"],
            catalysts=["news_event"],
            data_concepts=["news sentiment"],
            horizon_days=20,
            expected_turnover="medium",
            settings_recommendation=SettingsRecommendation(
                baseline=BrainConfig(),
                rationale=(
                    "Use industry neutralization as the controlled baseline."
                ),
                evidence_summary=(
                    "No comparable campaign evidence exists before round one."
                ),
                evidence_label="insufficient",
            ),
            falsification_conditions=["The reversal is absent out of sample"],
            novelty_statement="No matching campaign exists in this fixture.",
            candidate_budget=1,
        )
        first = ResearchProposal(
            hypothesis=hypothesis,
            candidates=[
                self.candidate(
                    operator(
                        "ts_zscore",
                        operator("vec_avg", field("nws18_qep")),
                        literal(20),
                    )
                )
            ],
        )
        second_hypothesis = hypothesis.model_copy(
            deep=True,
            update={
                "id": "provider-second-hypothesis",
                "title": "A different title that must not replace the root",
            },
        )
        second = ResearchProposal(
            hypothesis=second_hypothesis,
            candidates=[
                self.candidate(
                    operator(
                        "ts_mean",
                        operator("vec_avg", field("nws18_qep")),
                        literal(20),
                    )
                )
            ],
        )
        repository = Mock()
        orchestrator = AlphaResearchOrchestrator(
            catalog=self.catalog,
            repository=repository,
            policy=SimulationPolicy(max_candidates_per_run=1),
        )
        executed = []

        def execute_round(idea, proposal, **kwargs):
            executed.append((proposal, kwargs))
            candidate = proposal.candidates[0]
            accepted = len(executed) == 2
            return ResearchReport(
                run=ResearchRun(
                    idea=idea,
                    hypothesis_id=proposal.hypothesis.id,
                    campaign_id=kwargs["campaign_id"],
                    iteration_number=kwargs["iteration_number"],
                ),
                proposal=proposal,
                compiled=[self.compiler.compile(candidate)],
                simulations=[
                    SimulationOutcome(
                        candidate_id=candidate.id,
                        expression_hash=str(len(executed)),
                        fastexpr="fixture",
                        alpha_id=f"alpha-{len(executed)}",
                        success=True,
                    )
                ],
                evaluations=[
                    EvaluationDecision(
                        candidate_id=candidate.id,
                        alpha_id=f"alpha-{len(executed)}",
                        accepted=accepted,
                        status=(
                            RunStatus.ACCEPTED
                            if accepted
                            else RunStatus.REJECTED
                        ),
                        reasons=[],
                        metrics={
                            "sharpe": 1.5 if accepted else -1.5,
                            "fitness": 1.2 if accepted else 0.2,
                        },
                    )
                ],
            )

        orchestrator.execute_proposal = Mock(side_effect=execute_round)
        with patch(
            "alpha_orchestrator.manager.AlphaResearchPlanner.plan",
            side_effect=[first, second],
        ) as planner:
            report = orchestrator.run_campaign(
                "Test news overreaction implementations",
                campaign_policy=CampaignPolicy(
                    batch_size=1,
                    max_rounds=3,
                    max_total_simulations=3,
                    stop_after_stalled_rounds=2,
                    confirmation_rounds=0,
                ),
            )

        self.assertEqual(report.campaign.status, CampaignStatus.ACCEPTED)
        self.assertEqual(report.current_iteration, 2)
        self.assertEqual(report.campaign.rounds_completed, 2)
        self.assertEqual(report.campaign.simulations_used, 2)
        self.assertEqual(
            executed[1][0].hypothesis.title,
            hypothesis.title,
        )
        self.assertEqual(
            executed[1][0].candidates[0].parent_candidate_id,
            executed[0][0].candidates[0].id,
        )
        self.assertEqual(
            executed[1][0].candidates[0].iteration_number,
            2,
        )
        self.assertEqual(
            executed[1][0].candidates[0].variation_type,
            "sign_flip",
        )
        self.assertEqual(
            executed[1][0].candidates[0].expression.operator,
            "reverse",
        )
        self.assertEqual(
            executed[1][0].candidates[0].expression.arguments[0],
            executed[0][0].candidates[0].expression,
        )
        self.assertIn(
            "Continue the existing hypothesis campaign",
            planner.call_args_list[1].args[0],
        )
        repository.create_campaign.assert_called_once()
        self.assertGreaterEqual(repository.update_campaign.call_count, 2)

    def test_plain_json_proposal_is_recovered_when_provider_skips_tool(self):
        hypothesis = HypothesisSpec(
            title="News overreaction reverses over the next month",
            economic_rationale=(
                "Investors may initially overreact to unusually negative "
                "company news before prices normalize."
            ),
            expected_direction="negative",
            research_domains=["news_sentiment"],
            mechanisms=["mean_reversion"],
            catalysts=["news_event"],
            data_concepts=["news sentiment"],
            horizon_days=20,
            expected_turnover="medium",
            settings_recommendation=SettingsRecommendation(
                baseline=BrainConfig(),
                rationale=(
                    "Use the initial industry-neutral configuration as the "
                    "mechanism-aligned baseline."
                ),
                evidence_summary=(
                    "Comparable settings evidence is unavailable in this test."
                ),
                evidence_label="insufficient",
            ),
            falsification_conditions=["The reversal is absent out of sample"],
            novelty_statement="No comparable prior test exists in this fixture.",
            candidate_budget=1,
        )
        proposal = ResearchProposal(
            hypothesis=hypothesis,
            candidates=[
                self.candidate(
                    operator(
                        "ts_zscore",
                        operator("vec_avg", field("nws18_qep")),
                        literal(20),
                    )
                )
            ],
        )
        provider_output = (
            "Here is the completed proposal:\n```json\n"
            + proposal.model_dump_json()
            + "\n```"
        )

        recovered = proposal_from_unstructured_output(provider_output)

        self.assertIsNotNone(recovered)
        self.assertEqual(recovered.hypothesis.title, hypothesis.title)
        self.assertEqual(len(recovered.candidates), 1)

    def test_plain_json_repair_uses_declared_baseline(self):
        hypothesis = HypothesisSpec(
            title="Earnings surprises diffuse gradually into prices",
            economic_rationale=(
                "Investors may incorporate unexpected earnings information "
                "gradually after quarterly announcements."
            ),
            expected_direction="positive",
            research_domains=["earnings"],
            mechanisms=["information_diffusion"],
            catalysts=["earnings_release"],
            data_concepts=["earnings surprise"],
            horizon_days=20,
            expected_turnover="medium",
            settings_recommendation=SettingsRecommendation(
                baseline=BrainConfig(),
                rationale="Use the standard controlled baseline configuration.",
                evidence_summary=(
                    "Comparable stored setting evidence is currently limited."
                ),
                evidence_label="insufficient",
            ),
            falsification_conditions=["No drift appears out of sample"],
            novelty_statement="No comparable prior test exists in this fixture.",
            candidate_budget=1,
        )
        proposal = ResearchProposal(
            hypothesis=hypothesis,
            candidates=[self.candidate(operator("rank", field("close")))],
        )
        payload = proposal.model_dump(mode="json")
        payload["hypothesis"]["candidate_budget"] = 0
        payload["candidates"][0]["settings_role"] = "alternative"
        payload["candidates"][0]["settings"]["neutralization"] = "MARKET"
        payload["candidates"][0]["settings_rationale"] = ""

        recovered = proposal_from_unstructured_output(json.dumps(payload))

        self.assertIsNotNone(recovered)
        self.assertEqual(recovered.hypothesis.candidate_budget, 1)
        self.assertEqual(recovered.candidates[0].settings_role, "baseline")
        self.assertEqual(
            recovered.candidates[0].settings,
            recovered.hypothesis.settings_recommendation.baseline,
        )

    def test_non_proposal_text_is_not_treated_as_valid_output(self):
        self.assertIsNone(
            proposal_from_unstructured_output(
                "Research is complete, but no proposal was submitted."
            )
        )

    def test_planner_proposal_is_constrained_to_code_owned_budget(self):
        hypothesis = HypothesisSpec(
            title="Bounded analyst-revision candidates",
            economic_rationale=(
                "Analyst estimate revisions may diffuse into prices over "
                "several economically distinct horizons."
            ),
            expected_direction="positive",
            research_domains=["estimates"],
            mechanisms=["information_diffusion"],
            catalysts=["analyst_revision"],
            data_concepts=["estimate revisions"],
            horizon_days=20,
            expected_turnover="medium",
            settings_recommendation=SettingsRecommendation(
                baseline=BrainConfig(),
                rationale=(
                    "Use the initial configuration as the controlled baseline."
                ),
                evidence_summary=(
                    "Stored evidence is insufficient to change the baseline."
                ),
                evidence_label="insufficient",
            ),
            falsification_conditions=["The effect is absent out of sample"],
            novelty_statement="No matching bounded test exists in this fixture.",
            candidate_budget=3,
        )
        proposal = ResearchProposal(
            hypothesis=hypothesis,
            candidates=[
                self.candidate(operator("rank", field("close"))),
                self.candidate(operator("rank", field("volume"))),
                self.candidate(
                    operator(
                        "ts_zscore",
                        operator("vec_avg", field("nws18_qep")),
                        literal(20),
                    )
                ),
            ],
        )

        constrained = constrain_planner_proposal(proposal, 1)

        self.assertEqual(len(constrained.candidates), 1)
        self.assertEqual(constrained.hypothesis.candidate_budget, 1)
        self.assertEqual(
            constrained.hypothesis.settings_recommendation.alternatives,
            [],
        )

    def test_finalizer_uses_plain_json_without_tools_or_response_format(self):
        finalizer = build_json_proposal_finalizer("provider-model")

        self.assertEqual(finalizer.tools, [])
        self.assertIsNone(finalizer.output_type)
        self.assertIsNone(finalizer.model_settings.tool_choice)
        self.assertIn(
            "ResearchProposal JSON schema",
            finalizer.instructions,
        )
        self.assertIn("economic_rationale under 600", finalizer.instructions)
        self.assertIn("at most 4 items", finalizer.instructions)
        self.assertIn("raw JSON object", JSON_PROPOSAL_FINALIZATION_REQUEST)
        self.assertNotIn(
            "submit_research_proposal",
            JSON_PROPOSAL_FINALIZATION_REQUEST,
        )
        self.assertIn("Correct", JSON_PROPOSAL_CORRECTION_REQUEST)
        self.assertNotIn(
            "submit_research_proposal",
            JSON_PROPOSAL_CORRECTION_REQUEST,
        )

    def test_planner_limits_load_bounded_defaults(self):
        with patch.dict(os.environ, {}, clear=True):
            limits = PlannerLimits.from_env()

        self.assertEqual(limits.exploration_turns, 16)
        self.assertEqual(limits.finalization_attempts, 2)
        self.assertEqual(limits.timeout_seconds, 900)

    def test_planner_limits_reserve_finalization_turns(self):
        with patch.dict(
            os.environ,
            {
                "ALPHA_AGENT_MAX_TURNS": "10",
                "ALPHA_AGENT_EXPLORATION_TURNS": "9",
                "ALPHA_AGENT_FINALIZATION_ATTEMPTS": "2",
            },
            clear=True,
        ):
            with self.assertRaisesRegex(ValueError, "cannot exceed"):
                PlannerLimits.from_env()

    def test_planning_ledger_caches_and_enforces_tool_budget(self):
        ledger = PlanningEvidenceLedger()
        loader = Mock(return_value=[{"id": "dataset-a"}])

        first = ledger.request(
            "search_datasets",
            {"query": "earnings", "limit": 10},
            limit=1,
            loader=loader,
        )
        cached = ledger.request(
            "search_datasets",
            {"query": "earnings", "limit": 10},
            limit=1,
            loader=loader,
        )
        exhausted = ledger.request(
            "search_datasets",
            {"query": "macro", "limit": 10},
            limit=1,
            loader=loader,
        )

        self.assertEqual(first, cached)
        self.assertEqual(loader.call_count, 1)
        self.assertEqual(ledger.cache_hits, 1)
        self.assertEqual(json.loads(exhausted)["status"], "budget_exhausted")

    def test_campaign_memory_prefetch_uses_root_hypothesis_not_full_prompt(self):
        prompt = (
            "Continue the existing hypothesis campaign.\n\nRoot hypothesis:\n"
            + json.dumps(
                {
                    "title": "Estimate revisions diffuse into returns",
                    "research_domains": ["estimates"],
                    "mechanisms": ["information_diffusion"],
                    "data_concepts": ["analyst revisions"],
                }
            )
            + "\n\nBest candidate ID:\ncandidate-1\n\n"
            + ("large prior evidence " * 1000)
        )

        query = _planning_memory_query(prompt)

        self.assertIn("Estimate revisions diffuse", query)
        self.assertIn("information_diffusion", query)
        self.assertLessEqual(len(query), 1000)
        self.assertNotIn("large prior evidence", query)

    def test_campaign_skips_only_round_after_bounded_planning_recovery(self):
        repository = Mock()
        orchestrator = AlphaResearchOrchestrator(
            catalog=self.catalog,
            repository=repository,
            policy=SimulationPolicy(max_candidates_per_run=8),
        )
        orchestrator.execute_proposal = Mock()
        exhausted = PlanningExhaustedError(
            "fixture planning exhaustion",
            diagnostics={"turns_used": 16},
            evidence_context="fixture evidence",
        )

        with patch(
            "alpha_orchestrator.manager.AlphaResearchPlanner.plan",
            side_effect=[exhausted, exhausted],
        ) as planner:
            report = orchestrator.run_campaign(
                "Test bounded campaign recovery",
                campaign_policy=CampaignPolicy(
                    batch_size=8,
                    max_rounds=1,
                    max_total_simulations=8,
                ),
            )

        self.assertEqual(planner.call_count, 2)
        self.assertEqual(report.campaign.status, CampaignStatus.COMPLETED)
        self.assertEqual(report.current_iteration, 1)
        self.assertEqual(report.campaign.rounds_completed, 0)
        self.assertEqual(len(report.planning_failures), 1)
        self.assertEqual(
            report.planning_failures[0]["retry_candidate_budget"],
            4,
        )
        orchestrator.execute_proposal.assert_not_called()

    def test_settings_alternative_changes_one_factor_and_reuses_expression(self):
        baseline = BrainConfig()
        alternative = baseline.model_copy(update={"neutralization": "MARKET"})
        recommendation = SettingsRecommendation(
            baseline=baseline,
            alternatives=[alternative],
            rationale=(
                "Compare industry and market controls while holding the signal "
                "and every other simulation setting fixed."
            ),
            evidence_summary=(
                "Stored evidence is insufficient, so this is a controlled "
                "mechanism test rather than a claimed historical optimum."
            ),
            evidence_label="insufficient",
        )
        hypothesis = HypothesisSpec(
            title="Controlled neutralization comparison",
            economic_rationale=(
                "Industry-relative news effects may differ from broad market effects."
            ),
            expected_direction="negative",
            research_domains=["news_sentiment"],
            mechanisms=["mean_reversion"],
            catalysts=["news_event"],
            data_concepts=["news sentiment"],
            horizon_days=20,
            expected_turnover="medium",
            settings_recommendation=recommendation,
            falsification_conditions=["Neither setting clears research gates"],
            novelty_statement="No controlled settings comparison exists.",
            candidate_budget=2,
        )
        expression = operator(
            "ts_zscore",
            operator("vec_avg", field("nws18_qep")),
            literal(20),
        )

        proposal = ResearchProposal(
            hypothesis=hypothesis,
            candidates=[
                AlphaCandidate(
                    name="Industry baseline",
                    rationale="Test the signal using industry controls.",
                    expression=expression,
                    settings=baseline,
                    settings_role="baseline",
                    settings_rationale=(
                        "This is the evidence comparison's declared baseline."
                    ),
                ),
                AlphaCandidate(
                    name="Market alternative",
                    rationale="Test only the neutralization change.",
                    expression=expression,
                    settings=alternative,
                    settings_role="alternative",
                    settings_rationale=(
                        "Changes only neutralization to isolate its contribution."
                    ),
                ),
            ],
        )

        self.assertEqual(len(proposal.candidates), 2)

    def test_settings_alternative_rejects_multiple_changes(self):
        baseline = BrainConfig()
        alternative = baseline.model_copy(
            update={"neutralization": "MARKET", "decay": 5}
        )

        with self.assertRaisesRegex(ValueError, "exactly one tunable setting"):
            SettingsRecommendation(
                baseline=baseline,
                alternatives=[alternative],
                rationale=(
                    "This deliberately invalid recommendation changes two "
                    "settings at once."
                ),
                evidence_summary=(
                    "The test verifies that confounded comparisons are rejected."
                ),
                evidence_label="insufficient",
            )

    def test_campaign_freezes_selected_structural_context_after_round_one(self):
        root_settings = BrainConfig(region="USA", universe="TOP3000", delay=1)
        proposed_settings = BrainConfig(
            region="EUR",
            universe="TOP2500",
            delay=1,
            decay=5,
        )

        def hypothesis(title: str, settings: BrainConfig) -> HypothesisSpec:
            return HypothesisSpec(
                title=title,
                economic_rationale=(
                    "A persistent information effect should diffuse into "
                    "cross-sectional equity returns over several weeks."
                ),
                expected_direction="positive",
                research_domains=["estimates"],
                mechanisms=["information_diffusion"],
                catalysts=["analyst_revision"],
                data_concepts=["estimate revisions"],
                horizon_days=20,
                expected_turnover="medium",
                settings_recommendation=SettingsRecommendation(
                    baseline=settings,
                    rationale=(
                        "Use a mechanism-matched baseline while preserving a "
                        "controlled campaign context."
                    ),
                    evidence_summary=(
                        "Comparable evidence is currently too sparse to claim "
                        "historical setting superiority."
                    ),
                    evidence_label="insufficient",
                ),
                falsification_conditions=["The signal fails research gates"],
                novelty_statement="No identical prior implementation exists.",
                candidate_budget=1,
            )

        root = hypothesis("Estimate revisions diffuse into returns", root_settings)
        proposed = hypothesis("Different provider title", proposed_settings)
        proposal = ResearchProposal(
            hypothesis=proposed,
            candidates=[
                AlphaCandidate(
                    name="Revision implementation",
                    rationale="Test the estimate revision diffusion mechanism.",
                    expression=field("close"),
                    settings=proposed_settings,
                    settings_role="baseline",
                    settings_rationale=(
                        "Use the proposal's declared baseline simulation settings."
                    ),
                )
            ],
        )

        prepared = AlphaResearchOrchestrator._prepare_campaign_proposal(
            proposal,
            root,
            iteration=2,
            batch_size=1,
        )

        baseline = prepared.hypothesis.settings_recommendation.baseline
        self.assertEqual(baseline.region, "USA")
        self.assertEqual(baseline.universe, "TOP3000")
        self.assertEqual(baseline.decay, 5)
        self.assertEqual(prepared.candidates[0].settings.region, "USA")
        self.assertEqual(prepared.candidates[0].settings.decay, 5)

    def test_research_proposal_is_valid_strict_agent_output(self):
        schema = AgentOutputSchema(ResearchProposal)
        self.assertIn("$defs", schema.json_schema())

    def test_provider_placeholder_ids_are_replaced_with_uuids(self):
        hypothesis = HypothesisSpec(
            title="Placeholder ID normalization",
            economic_rationale=(
                "Provider-generated identifiers must not reach UUID database columns."
            ),
            expected_direction="conditional",
            research_domains=["technical"],
            mechanisms=["mean_reversion"],
            data_concepts=["price reversal"],
            horizon_days=20,
            expected_turnover="medium",
            settings_recommendation=SettingsRecommendation(
                baseline=BrainConfig(),
                rationale=(
                    "Industry neutralization remains the controlled baseline."
                ),
                evidence_summary=(
                    "No comparable historical settings evidence exists."
                ),
                evidence_label="insufficient",
            ),
            falsification_conditions=["The signal fails deterministic gates"],
            novelty_statement="No matching prior hypothesis was retrieved.",
            candidate_budget=1,
        )
        candidate = self.candidate(field("close"))
        raw = {
            "hypothesis": {
                **hypothesis.model_dump(mode="json"),
                "id": "hyp-001",
            },
            "candidates": [
                {
                    **candidate.model_dump(mode="json"),
                    "id": "candidate-001",
                    "hypothesis_id": "hyp-001",
                }
            ],
        }

        proposal = ResearchProposal.model_validate(raw)

        UUID(proposal.hypothesis.id)
        UUID(proposal.candidates[0].id)
        self.assertEqual(
            proposal.candidates[0].hypothesis_id,
            proposal.hypothesis.id,
        )

        direct_hypothesis = HypothesisSpec(
            **{
                **hypothesis.model_dump(mode="json"),
                "id": "direct-hypothesis",
            }
        )
        direct_candidate = AlphaCandidate(
            **{
                **candidate.model_dump(mode="json"),
                "id": "direct-candidate",
                "hypothesis_id": "wrong-parent",
            }
        )
        direct_proposal = ResearchProposal(
            hypothesis=direct_hypothesis,
            candidates=[direct_candidate],
        )
        UUID(direct_proposal.hypothesis.id)
        UUID(direct_proposal.candidates[0].id)
        self.assertEqual(
            direct_proposal.candidates[0].hypothesis_id,
            direct_proposal.hypothesis.id,
        )

    def test_dotenv_loader_does_not_execute_shell(self):
        with tempfile.TemporaryDirectory() as directory:
            env_file = Path(directory) / ".env"
            marker = Path(directory) / "should-not-exist"
            env_file.write_text(
                f'SAFE_TEST_KEY="value"\nBAD=$(touch {marker})\n',
                encoding="utf-8",
            )
            os.environ.pop("SAFE_TEST_KEY", None)
            load_dotenv(env_file)

            self.assertEqual(os.environ["SAFE_TEST_KEY"], "value")
            self.assertFalse(marker.exists())

    def test_post_action_review_is_available_to_planner(self):
        review = load_post_action_review()

        self.assertIn("Pitfall registry", review)
        self.assertIn("vRveEr7Q", review)
        self.assertIn("semantic similarity", review.lower())


if __name__ == "__main__":
    unittest.main()
