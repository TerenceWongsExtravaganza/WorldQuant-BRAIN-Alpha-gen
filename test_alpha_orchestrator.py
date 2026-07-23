import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock, patch
from uuid import UUID

from agents.agent_output import AgentOutputSchema

from alpha_orchestrator.brain import (
    DeterministicEvaluator,
    SimulationBudget,
    SimulationBudgetExceeded,
)
from alpha_orchestrator.catalog import CatalogService
from alpha_orchestrator.env import load_dotenv
from alpha_orchestrator.fastexpr import (
    ExpressionValidationError,
    FastExprCompiler,
)
from alpha_orchestrator.manager import (
    AlphaResearchOrchestrator,
    build_json_proposal_finalizer,
    constrain_planner_proposal,
    load_post_action_review,
    proposal_from_unstructured_output,
)
from alpha_orchestrator.models import (
    AlphaCandidate,
    BrainConfig,
    ExpressionNode,
    HypothesisSpec,
    ResearchProposal,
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
        expected_report = object()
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
