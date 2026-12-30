import os
import unittest
from unittest.mock import Mock, patch

from alpha_orchestrator.campaign_feedback import (
    diagnose,
    direction_warning,
    refinement_parents,
    refinement_slots,
    result_rows,
)
from alpha_orchestrator.catalog import CatalogService
from alpha_orchestrator.fastexpr import FastExprCompiler
from alpha_orchestrator.manager import (
    AlphaResearchOrchestrator,
    AlphaResearchPlanner,
    _fit_injected_candidates,
    _planning_memory_query,
    campaign_candidate_score,
)
from alpha_orchestrator.models import (
    AlphaCandidate,
    BrainConfig,
    CampaignReport,
    EvaluationDecision,
    ExpressionNode,
    HypothesisSpec,
    ResearchCampaign,
    ResearchProposal,
    ResearchReport,
    ResearchRun,
    RunStatus,
    SettingsRecommendation,
    SimulationOutcome,
)


def field(field_id):
    return ExpressionNode(kind="field", field_id=field_id)


def literal(value):
    return ExpressionNode(kind="literal", literal=value)


def operator(name, *arguments):
    return ExpressionNode(kind="operator", operator=name, arguments=list(arguments))


SIGNAL = operator("ts_zscore", operator("vec_avg", field("nws18_qep")), literal(20))
OTHER = operator("ts_mean", operator("vec_avg", field("nws18_qep")), literal(20))


def hypothesis(budget=8, alternatives=()):
    return HypothesisSpec(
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
            rationale="Use industry neutralization as the controlled baseline.",
            evidence_summary="No comparable campaign evidence exists yet.",
            evidence_label="insufficient",
            alternatives=list(alternatives),
        ),
        falsification_conditions=["The reversal is absent out of sample"],
        novelty_statement="No matching campaign exists in this fixture.",
        candidate_budget=budget,
    )


def candidate(expression, *, role="baseline", settings=None, name="Candidate"):
    return AlphaCandidate(
        name=name,
        rationale="Normalize aggregate news sentiment over one month.",
        expression=expression,
        settings=settings or BrainConfig(),
        settings_role=role,
        settings_rationale="Use the declared settings for this feedback test.",
    )


def decision(candidate_id, *, sharpe, fitness=0.5, turnover=0.3, accepted=False):
    return EvaluationDecision(
        candidate_id=candidate_id,
        alpha_id="alpha",
        accepted=accepted,
        status=RunStatus.ACCEPTED if accepted else RunStatus.REJECTED,
        reasons=[],
        metrics={"sharpe": sharpe, "fitness": fitness, "turnover": turnover},
    )


def outcome(candidate_id, fastexpr, tests=()):
    return SimulationOutcome(
        candidate_id=candidate_id,
        expression_hash=fastexpr,
        fastexpr=fastexpr,
        alpha_id="alpha",
        success=True,
        tests=list(tests),
    )


def campaign_with(results):
    """results: list of (candidate, sharpe, turnover, tests)."""

    report = ResearchReport(
        run=ResearchRun(idea="idea", iteration_number=1),
        proposal=ResearchProposal(
            hypothesis=hypothesis(),
            candidates=[item[0] for item in results],
        ),
        simulations=[
            outcome(item[0].id, f"expr-{index}", item[3])
            for index, item in enumerate(results)
        ],
        evaluations=[
            decision(item[0].id, sharpe=item[1], turnover=item[2])
            for item in results
        ],
    )
    return CampaignReport(campaign=ResearchCampaign(idea="idea"), rounds=[report])


class DiagnosisTests(unittest.TestCase):
    def test_turnover_sign_and_correlation_map_to_levers(self):
        noisy = diagnose(
            decision("c", sharpe=0.9, turnover=1.3),
            outcome(
                "c",
                "x",
                [{"name": "PROD_CORRELATION", "value": 0.9, "result": "FAIL"}],
            ),
        )
        self.assertTrue(any("ts_decay_linear" in item for item in noisy))
        self.assertTrue(any("change the field" in item for item in noisy))

        reversed_signal = diagnose(decision("c", sharpe=-0.8), outcome("c", "x"))
        self.assertTrue(any("reverse(" in item for item in reversed_signal))

    def test_close_sharpe_with_low_fitness_points_at_turnover(self):
        advice = diagnose(decision("c", sharpe=1.1, fitness=0.6), outcome("c", "x"))
        self.assertTrue(any("fitness is low" in item for item in advice))

    def test_sub_universe_failure_blames_small_stocks(self):
        advice = " ".join(
            diagnose(
                decision("c", sharpe=1.4),
                outcome("c", "x", [{"name": "LOW_SUB_UNIVERSE_SHARPE", "result": "FAIL"}]),
            )
        )
        self.assertIn("smaller, less liquid stocks", advice)
        self.assertNotIn("large names", advice)

    def test_factor_exposure_and_thin_coverage_are_named(self):
        decided = decision("c", sharpe=0.9, fitness=0.8, turnover=0.1)
        decided.metrics.update(
            {
                "longCount": 626,
                "shortCount": 634,
                "riskNeutralized": {"sharpe": 0.3},
            }
        )
        advice = diagnose(
            decided,
            outcome("c", "x", [{"name": "CONCENTRATED_WEIGHT", "result": "FAIL"}]),
            universe="TOP3000",
        )
        self.assertTrue(any("1260 of 3000" in item for item in advice))
        self.assertTrue(any("ts_backfill" in item for item in advice))
        self.assertTrue(any("risk-neutralized Sharpe is only 0.30" in item for item in advice))

    def test_direction_warning_follows_sign_flip_lineage(self):
        original = candidate(SIGNAL)
        flipped = candidate(operator("reverse", SIGNAL)).model_copy(
            update={"variation_type": "sign_flip", "parent_candidate_id": original.id}
        )
        child = candidate(operator("rank", operator("reverse", SIGNAL))).model_copy(
            update={
                "variation_type": "refine_promising",
                "parent_candidate_id": flipped.id,
            }
        )
        report = campaign_with(
            [(original, -0.6, 0.2, []), (flipped, 0.6, 0.2, []), (child, 0.9, 0.2, [])]
        )
        rows = result_rows(report, score=campaign_candidate_score)
        self.assertIn("DIRECTION WARNING", direction_warning(rows))

        plain = campaign_with([(candidate(OTHER), 0.9, 0.2, [])])
        self.assertIsNone(
            direction_warning(result_rows(plain, score=campaign_candidate_score))
        )

    def test_refinement_split(self):
        self.assertEqual(refinement_slots(8, has_parents=True), 5)
        self.assertEqual(refinement_slots(1, has_parents=True), 1)
        self.assertEqual(refinement_slots(8, has_parents=False), 0)

    def test_rows_are_ranked_and_readable(self):
        weak, strong = candidate(SIGNAL), candidate(OTHER)
        report = campaign_with(
            [(weak, 0.2, 0.3, []), (strong, 1.1, 0.4, [])]
        )
        rows = result_rows(report, score=campaign_candidate_score)
        self.assertEqual(rows[0]["candidate_id"], strong.id)
        self.assertEqual(rows[0]["fastexpr"], "expr-1")
        self.assertEqual(
            [row["candidate_id"] for row in refinement_parents(rows)],
            [strong.id, weak.id],
        )


class CampaignRoundTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalog = CatalogService()
        cls.orchestrator = AlphaResearchOrchestrator(
            catalog=cls.catalog,
            repository=Mock(),
        )

    def test_iteration_prompt_names_parents_and_split(self):
        parent = candidate(OTHER)
        report = campaign_with([(parent, 1.0, 0.9, [])])
        prompt = self.orchestrator._campaign_iteration_prompt(
            report,
            hypothesis(),
            batch_size=8,
            best_candidate_id=parent.id,
            seen_expression_hashes=set(),
        )
        self.assertIn("5 REFINE slots and 3 EXPLORE slots", prompt)
        self.assertIn(parent.id, prompt)
        self.assertIn("turnover 0.9", prompt)
        self.assertIn("ts_decay_linear", prompt)
        self.assertIn("Grounded catalog", prompt)
        query = _planning_memory_query(prompt)
        self.assertIn("News overreaction reverses", query)
        self.assertNotIn("REFINE", query)

    def test_spare_candidates_fill_failed_slots_and_are_otherwise_unused(self):
        from alpha_orchestrator.models import SimulationPolicy

        orchestrator = AlphaResearchOrchestrator(
            catalog=self.catalog,
            repository=Mock(),
            policy=SimulationPolicy(max_candidates_per_run=2),
        )
        broken = candidate(operator("group", OTHER), name="Broken")
        proposal = ResearchProposal(
            hypothesis=hypothesis(budget=3),
            candidates=[
                broken,
                candidate(OTHER, name="First"),
                candidate(SIGNAL, name="Spare"),
            ],
        )
        report = orchestrator.execute_proposal(
            "idea", proposal, spare_candidates=1, max_compiled=2
        )
        self.assertEqual(len(report.compiled), 2)
        self.assertIn(broken.id, report.compile_errors)

        healthy = ResearchProposal(
            hypothesis=hypothesis(budget=3),
            candidates=[
                candidate(OTHER, name="First"),
                candidate(SIGNAL, name="Second"),
                candidate(operator("rank", OTHER), name="Spare"),
            ],
        )
        report = orchestrator.execute_proposal(
            "idea", healthy, spare_candidates=1, max_compiled=2
        )
        self.assertEqual(
            [item.candidate.name for item in report.compiled],
            ["First", "Second"],
        )

    def test_moderately_negative_sharpe_is_sign_flipped(self):
        parent = candidate(SIGNAL)
        report = campaign_with([(parent, -0.8, 0.3, [])])
        proposal = ResearchProposal(
            hypothesis=hypothesis(budget=2),
            candidates=[candidate(OTHER)],
        )
        flipped = AlphaResearchOrchestrator._inject_negative_sharpe_sign_flip(
            proposal, report, iteration=2, batch_size=2
        )
        self.assertEqual(flipped.candidates[0].variation_type, "sign_flip")
        self.assertEqual(flipped.candidates[0].expression.operator, "reverse")

    def test_high_turnover_parent_gets_a_smoothed_child(self):
        parent = candidate(SIGNAL)
        report = campaign_with([(parent, 0.9, 1.4, [])])
        planned = ResearchProposal(
            hypothesis=hypothesis(budget=3),
            candidates=[
                candidate(OTHER, name="Planner one"),
                candidate(
                    operator("rank", OTHER), name="Planner two"
                ),
                candidate(operator("zscore", OTHER), name="Planner three"),
            ],
        )
        result = AlphaResearchOrchestrator._inject_turnover_smoothing(
            planned, report, iteration=2, batch_size=3
        )
        self.assertEqual(len(result.candidates), 3)
        smoothed = result.candidates[0]
        self.assertEqual(smoothed.expression.operator, "ts_decay_linear")
        self.assertEqual(smoothed.expression.arguments[0], SIGNAL)
        self.assertEqual(smoothed.parent_candidate_id, parent.id)
        compiler = FastExprCompiler(
            operators=self.catalog.operators, fields=self.catalog.fields
        )
        self.assertIn("ts_decay_linear(", compiler.compile(smoothed).fastexpr)

        small = AlphaResearchOrchestrator._inject_turnover_smoothing(
            planned, report, iteration=2, batch_size=2
        )
        self.assertIs(small, planned)

    def test_fitting_injected_candidates_drops_alternatives_first(self):
        alternative_settings = BrainConfig(decay=4)
        base = candidate(OTHER)
        proposal = ResearchProposal(
            hypothesis=hypothesis(budget=3, alternatives=[alternative_settings]),
            candidates=[
                base,
                candidate(
                    OTHER, role="alternative", settings=alternative_settings
                ),
                candidate(operator("rank", OTHER)),
            ],
        )
        fitted = _fit_injected_candidates(
            proposal, [candidate(SIGNAL, name="Injected")], 3
        )
        self.assertEqual(
            [item.settings_role for item in fitted.candidates],
            ["baseline", "baseline", "baseline"],
        )
        self.assertEqual(
            fitted.hypothesis.settings_recommendation.alternatives, []
        )

    def test_later_round_planning_skips_discovery_evidence(self):
        repository = Mock()
        planner = AlphaResearchPlanner(
            self.catalog, repository, config=BrainConfig(), candidate_budget=4
        )
        captured = {}

        class Stop(Exception):
            pass

        def fake_agent(**kwargs):
            captured.update(kwargs)
            raise Stop()

        with patch.dict(os.environ, {"ALPHA_AGENT_API_KEY": "test-key"}), patch(
            "agents.Agent", side_effect=fake_agent
        ):
            with self.assertRaises(Stop):
                planner.plan(
                    "Continue the existing hypothesis campaign.",
                    campaign_round=True,
                )

        repository.get_research_area_scorecards.assert_not_called()
        repository.search_research_memory.assert_not_called()
        self.assertIn("later round of an existing campaign", captured["instructions"])
        self.assertIn("REFINE slots", captured["instructions"])
        self.assertNotIn(
            "Do not fill the budget with nearby lookbacks",
            captured["instructions"],
        )

    def test_first_round_planning_keeps_discovery_rules(self):
        repository = Mock()
        repository.get_research_area_scorecards.return_value = []
        repository.search_research_memory.return_value = []
        planner = AlphaResearchPlanner(
            self.catalog, repository, config=BrainConfig(), candidate_budget=4
        )
        captured = {}

        class Stop(Exception):
            pass

        def fake_agent(**kwargs):
            captured.update(kwargs)
            raise Stop()

        with patch.dict(os.environ, {"ALPHA_AGENT_API_KEY": "test-key"}), patch(
            "agents.Agent", side_effect=fake_agent
        ):
            with self.assertRaises(Stop):
                planner.plan("Test whether negative news reverses")

        repository.search_research_memory.assert_called_once()
        self.assertIn("Form exactly one falsifiable", captured["instructions"])
        self.assertIn(
            "Do not fill the budget with nearby lookbacks",
            captured["instructions"],
        )


if __name__ == "__main__":
    unittest.main()


class LockedContextTests(unittest.TestCase):
    def test_cli_locks_only_explicit_structural_settings(self):
        from alpha_orchestrator.cli import _build_parser, _config, _locked_context_fields

        args = _build_parser().parse_args(["research", "idea", "--region", "chn"])
        self.assertEqual(_locked_context_fields(args), ("region",))
        config = _config(args)
        self.assertEqual((config.region, config.universe), ("CHN", "TOP3000"))

        default = _build_parser().parse_args(["research", "idea"])
        self.assertEqual(_locked_context_fields(default), ())

    def test_locked_region_overrides_planner_settings(self):
        orchestrator = AlphaResearchOrchestrator(
            catalog=CatalogService(),
            repository=Mock(),
            config=BrainConfig(region="CHN", universe="TOP2000A"),
            locked_context_fields=("region", "universe"),
        )
        proposal = ResearchProposal(
            hypothesis=hypothesis(budget=1),
            candidates=[candidate(OTHER)],
        )
        pinned = orchestrator._apply_locked_context(proposal)
        self.assertEqual(pinned.candidates[0].settings.region, "CHN")
        self.assertEqual(pinned.candidates[0].settings.universe, "TOP2000A")
        self.assertEqual(
            pinned.hypothesis.settings_recommendation.baseline.region, "CHN"
        )


class CompilerSyntaxTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        catalog = CatalogService()
        cls.compiler = FastExprCompiler(
            operators=catalog.operators, fields=catalog.fields
        )

    def compile(self, expression):
        return self.compiler.compile(candidate(expression)).fastexpr

    def test_optional_parameters_are_named(self):
        text = self.compile(operator("winsorize", OTHER, literal(4)))
        self.assertTrue(text.startswith("winsorize(ts_mean("), text)
        self.assertTrue(text.endswith(", std=4)"), text)
        backfilled = self.compile(operator("ts_backfill", OTHER, literal(20)))
        self.assertTrue(backfilled.endswith(", lookback=20)"), backfilled)
        decayed = self.compile(operator("ts_decay_linear", OTHER, literal(5)))
        self.assertTrue(decayed.endswith(", 5)"), decayed)

    def test_max_and_min_accept_two_inputs(self):
        self.assertTrue(self.compile(operator("max", OTHER, OTHER)).startswith("max("))
        self.assertTrue(self.compile(operator("min", OTHER, OTHER)).startswith("min("))

    def test_swapped_arguments_are_rejected(self):
        from alpha_orchestrator.fastexpr import ExpressionValidationError

        with self.assertRaises(ExpressionValidationError) as caught:
            self.compile(operator("winsorize", literal(4), OTHER))
        self.assertIn("argument order", str(caught.exception))
        with self.assertRaises(ExpressionValidationError):
            self.compile(operator("ts_mean", field("close"), OTHER))
        with self.assertRaises(ExpressionValidationError):
            self.compile(operator("group_neutralize", OTHER, literal(3)))

    def test_group_names_are_bare_identifiers(self):
        text = self.compile(
            operator("group_neutralize", OTHER, literal("subindustry"))
        )
        self.assertTrue(text.endswith(", subindustry)"), text)

    def test_missing_vector_reducer_is_added_by_repair(self):
        raw = candidate(operator("ts_zscore", field("nws18_qep"), literal(20)))
        with self.assertRaises(Exception):
            self.compiler.compile(raw)
        repaired, repairs = self.compiler.repair_redundant_vector_reducers(raw)
        self.assertTrue(repairs)
        self.assertEqual(
            self.compiler.compile(repaired).fastexpr,
            "ts_zscore(vec_avg(nws18_qep), 20)",
        )


class OverlongTextTests(unittest.TestCase):
    def test_overlong_narrative_is_trimmed_not_rejected(self):
        payload = hypothesis().model_dump(mode="json")
        payload["novelty_statement"] = "x" * 1500
        payload["data_concepts"] = [f"concept {i}" for i in range(20)]
        restored = HypothesisSpec.model_validate(payload)
        self.assertEqual(len(restored.novelty_statement), 1000)
        self.assertEqual(len(restored.data_concepts), 12)


class CancelledBatchRetryTests(unittest.TestCase):
    def test_alphas_cancelled_by_a_bad_neighbour_are_retried_alone(self):
        import sys
        import types

        from alpha_orchestrator.brain import BrainExecutor
        from alpha_orchestrator.models import SimulationPolicy

        catalog = CatalogService()
        compiler = FastExprCompiler(operators=catalog.operators, fields=catalog.fields)
        good, bad = candidate(OTHER, name="Good"), candidate(SIGNAL, name="Bad")
        good_text = compiler.compile(good).fastexpr
        calls = {}

        fake = types.ModuleType("ace_lib")
        fake.DEFAULT_CONFIG = {}
        fake.generate_alpha = lambda regular, **kwargs: {"type": "REGULAR", "regular": regular}

        def multi(session, payloads, **kwargs):
            calls["multi"] = len(payloads)
            return [{"alpha_id": None, "simulate_data": item} for item in payloads]

        def single(session, payloads, **kwargs):
            calls["single"] = [item["regular"] for item in payloads]
            return [
                {
                    "alpha_id": "ok" if item["regular"] == good_text else None,
                    "simulate_data": item,
                    "is_stats": [{"sharpe": 1.0}] if item["regular"] == good_text else None,
                }
                for item in payloads
            ]

        fake.simulate_alpha_list_multi = multi
        fake.simulate_alpha_list = single
        executor = BrainExecutor(
            session=object(),
            compiler=compiler,
            policy=SimulationPolicy(max_candidates_per_run=2),
        )
        with patch.dict(sys.modules, {"ace_lib": fake}):
            outcomes = executor.simulate([good, bad])

        self.assertEqual(calls["multi"], 2)
        self.assertEqual(len(calls["single"]), 2)
        by_id = {item.candidate_id: item for item in outcomes}
        self.assertTrue(by_id[good.id].success)
        self.assertFalse(by_id[bad.id].success)
        self.assertEqual(len(outcomes), 2)
        # Two in the batch plus two single retries were sent to BRAIN.
        self.assertEqual(executor.attempts, 4)

    def test_results_are_matched_on_expression_and_settings(self):
        from alpha_orchestrator.brain import _simulation_key

        base = {"regular": "rank(close)", "settings": {"region": "USA", "decay": 0}}
        same = {"regular": "rank(close)", "settings": {"region": "usa", "decay": 0.0}}
        other = {"regular": "rank(close)", "settings": {"region": "USA", "decay": 4}}
        self.assertEqual(_simulation_key(base), _simulation_key(same))
        self.assertNotEqual(_simulation_key(base), _simulation_key(other))
        # BRAIN echoes settings without testPeriod; the key must still match.
        sent = {"regular": "rank(close)", "settings": {"region": "USA", "testPeriod": "P0Y"}}
        echoed = {"regular": "rank(close)", "settings": {"region": "USA"}}
        self.assertEqual(_simulation_key(sent), _simulation_key(echoed))


class CompileFailedRoundTests(unittest.TestCase):
    def test_campaign_replans_after_a_round_that_compiles_nothing(self):
        from alpha_orchestrator.fastexpr import ExpressionValidationError
        from alpha_orchestrator.models import CampaignPolicy

        orchestrator = AlphaResearchOrchestrator(
            catalog=CatalogService(), repository=Mock()
        )
        first = ResearchProposal(
            hypothesis=hypothesis(budget=2), candidates=[candidate(SIGNAL)]
        )
        second = ResearchProposal(
            hypothesis=hypothesis(budget=2), candidates=[candidate(OTHER)]
        )
        calls = []

        def execute(idea, proposal, **kwargs):
            calls.append(kwargs["iteration_number"])
            report = ResearchReport(
                run=ResearchRun(
                    idea=idea,
                    campaign_id=kwargs["campaign_id"],
                    iteration_number=kwargs["iteration_number"],
                ),
                proposal=proposal,
            )
            orchestrator.last_report = report
            if len(calls) == 1:
                report.compile_errors[proposal.candidates[0].id] = (
                    "ts_zscore cannot consume raw VECTOR fields: x"
                )
                raise ExpressionValidationError("no candidate passed")
            return report

        orchestrator.execute_proposal = Mock(side_effect=execute)
        with patch(
            "alpha_orchestrator.manager.AlphaResearchPlanner.plan",
            side_effect=[first, second],
        ) as planner:
            result = orchestrator.run_campaign(
                "Test news overreaction",
                campaign_policy=CampaignPolicy(
                    batch_size=1,
                    max_rounds=2,
                    max_total_simulations=4,
                    stop_after_stalled_rounds=3,
                ),
            )

        self.assertEqual(calls, [1, 2])
        self.assertEqual(result.planning_failures[0]["status"], "COMPILE_FAILED")
        self.assertIn("raw VECTOR", planner.call_args_list[1].args[0])


class CorrelationGateTests(unittest.TestCase):
    def _executor(self):
        from alpha_orchestrator.brain import BrainExecutor

        catalog = CatalogService()
        compiler = FastExprCompiler(operators=catalog.operators, fields=catalog.fields)
        return BrainExecutor(session=object(), compiler=compiler)

    def _alpha(self, alpha_id, sharpe, fitness=1.2, turnover=0.3):
        from alpha_orchestrator.models import SimulationOutcome

        return SimulationOutcome(
            candidate_id=alpha_id,
            expression_hash=alpha_id,
            fastexpr="rank(close)",
            alpha_id=alpha_id,
            success=True,
            metrics={"sharpe": sharpe, "fitness": fitness, "turnover": turnover},
            tests=[{"name": "LOW_SHARPE", "result": "PASS"}],
        )

    def test_correlation_is_checked_only_for_alphas_that_pass(self):
        import types

        import pandas as pd

        checked = []

        def make(name):
            def check(session, alpha_id, threshold=0.7, timeout=None):
                checked.append((name, alpha_id))
                return pd.DataFrame(
                    [{"name": name, "result": "PASS", "value": 0.2, "limit": threshold}]
                )

            return check

        ace = types.SimpleNamespace(
            check_self_corr_test=make("SELF_CORRELATION"),
            check_prod_corr_test=make("PROD_CORRELATION"),
        )
        executor = self._executor()
        good, weak = self._alpha("good", 1.6), self._alpha("weak", 0.87)
        concentrated = self._alpha("concentrated", 1.6)
        concentrated.tests = [{"name": "CONCENTRATED_WEIGHT", "result": "FAIL"}]
        executor._add_correlations(ace, [good, weak, concentrated])

        self.assertEqual({alpha for _, alpha in checked}, {"good"})
        self.assertEqual(
            {test["name"] for test in good.tests},
            {"LOW_SHARPE", "SELF_CORRELATION", "PROD_CORRELATION"},
        )
        self.assertEqual(len(weak.tests), 1)

    def test_timed_out_correlation_blocks_acceptance(self):
        from alpha_orchestrator.brain import DeterministicEvaluator

        outcome = self._alpha("good", 1.6)
        outcome.tests.append(
            {"name": "PROD_CORRELATION", "result": "PENDING", "value": None}
        )
        decision = DeterministicEvaluator().evaluate(outcome)
        self.assertFalse(decision.accepted)
        self.assertTrue(any("timed out" in reason for reason in decision.reasons))

    def test_brain_pending_checks_do_not_block_acceptance(self):
        from alpha_orchestrator.brain import DeterministicEvaluator

        outcome = self._alpha("good", 1.6)
        outcome.tests += [
            {"name": "DATA_DIVERSITY", "result": "PENDING"},
            {"name": "REGULAR_SUBMISSION", "result": "PENDING"},
            {"name": "SELF_CORRELATION", "result": "PASS", "value": 0.2},
            {"name": "PROD_CORRELATION", "result": "PASS", "value": 0.3},
        ]
        self.assertTrue(DeterministicEvaluator().evaluate(outcome).accepted)

    def test_correlation_polling_stops_at_its_time_limit(self):
        import ace_lib

        class Response:
            status_code = 200
            headers = {"Retry-After": "1"}

        class Session:
            def get(self, url):
                return Response()

        with patch.object(ace_lib.time, "sleep"):
            frame = ace_lib.check_prod_corr_test(Session(), "abc", timeout=0.1)
        self.assertEqual(frame.iloc[0]["result"], "PENDING")


class CostAndDirectionTests(unittest.TestCase):
    def test_cost_note_only_for_cost_sensitive_regions(self):
        from alpha_orchestrator.campaign_feedback import cost_sensitive_region_note

        self.assertIsNone(cost_sensitive_region_note([{"settings": {"region": "USA"}}]))
        note = cost_sensitive_region_note([{"settings": {"region": "CHN"}}])
        self.assertIn("turnover", note)


class CorrelationOutageTests(unittest.TestCase):
    def test_server_errors_become_pending_not_pass(self):
        import ace_lib

        class Response:
            status_code = 500
            headers = {}

            def json(self):
                raise ValueError("html error page")

        class Session:
            def get(self, url):
                return Response()

        with patch.object(ace_lib.time, "sleep"):
            self_test = ace_lib.check_self_corr_test(Session(), "abc", timeout=5)
            prod_test = ace_lib.check_prod_corr_test(Session(), "abc", timeout=5)
        self.assertEqual(self_test.iloc[0]["result"], "PENDING")
        self.assertEqual(prod_test.iloc[0]["result"], "PENDING")
