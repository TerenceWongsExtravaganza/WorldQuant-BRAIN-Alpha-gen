import io
import json
import os
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import Mock, patch

from alpha_orchestrator import cli
from alpha_orchestrator.catalog import CatalogService
from alpha_orchestrator.models import CampaignReport, SimulationOutcome

HYPOTHESIS = {
    "title": "News tone drifts into prices",
    "economic_rationale": "Investors react slowly to the tone of company news.",
    "expected_direction": "positive",
    "research_domains": ["news_sentiment"],
    "mechanisms": ["information_diffusion"],
    "catalysts": ["news_event"],
    "data_concepts": ["news sentiment"],
    "horizon_days": 20,
    "expected_turnover": "medium",
    "falsification_conditions": ["Sharpe below 0.5"],
    "novelty_statement": "No matching campaign exists in this fixture.",
}


def candidate(name, expression, **extra):
    return {
        "name": name,
        "expression": expression,
        "rationale": "Measures the tone of recent company news.",
        **extra,
    }


ROUND_ONE = {
    "author": "claude-test",
    "hypothesis": HYPOTHESIS,
    "settings": {"decay": 3},
    "alternatives": [{"neutralization": "MARKET"}],
    "candidates": [
        candidate("Mean", "rank(ts_mean(nws18_qep, 20))"),
        candidate(
            "Mean, market",
            "rank(ts_mean(nws18_qep, 20))",
            settings={"neutralization": "MARKET"},
        ),
    ],
}


class FakeExecutor:
    """Stands in for BRAIN: records what it was asked to simulate."""

    batches: list = []
    sharpe = -0.9
    error = None

    def __init__(self, *, session, compiler, policy):
        self.compiler = compiler
        self.attempts = 0

    def simulate(self, candidates, *, progress_callback=None):
        compiled = [self.compiler.compile(item) for item in candidates]
        type(self).batches.append([item.fastexpr for item in compiled])
        if type(self).error is not None:
            raise type(self).error
        self.attempts = len(compiled)
        return [
            SimulationOutcome(
                candidate_id=item.candidate.id,
                expression_hash=item.expression_hash,
                fastexpr=item.fastexpr,
                alpha_id=f"alpha-{index}",
                success=True,
                metrics={
                    "sharpe": type(self).sharpe - index / 10,
                    "fitness": 0.4,
                    "turnover": 0.9,
                },
            )
            for index, item in enumerate(compiled)
        ]


class HandoffCommandTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        # The catalog is read from the repository, then reused: the tests
        # themselves run in an empty folder.
        cls.catalog = CatalogService()
        cls.catalog.operators, cls.catalog.fields

    def setUp(self):
        self.catalog.session = None
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        previous = os.getcwd()
        os.chdir(directory.name)
        self.addCleanup(os.chdir, previous)
        self.folder = Path(directory.name)
        FakeExecutor.batches = []
        FakeExecutor.sharpe = -0.9
        FakeExecutor.error = None
        self.session = Mock(return_value=Mock())
        environment = {
            key: value
            for key, value in os.environ.items()
            if not key.startswith(("ALPHA_", "OPENAI_", "SUPABASE_", "TELEGRAM_"))
        }
        for patcher in (
            patch.dict(os.environ, environment, clear=True),
            patch("alpha_orchestrator.cli.load_dotenv", return_value=False),
            patch(
                "alpha_orchestrator.cli.CatalogService",
                return_value=self.catalog,
            ),
            patch("alpha_orchestrator.cli._session", self.session),
            patch("alpha_orchestrator.manager.BrainExecutor", FakeExecutor),
            patch(
                "alpha_orchestrator.catalog.CatalogService.get_setting_options",
                return_value={},
            ),
            patch(
                "alpha_orchestrator.manager.AlphaResearchPlanner.plan",
                side_effect=AssertionError("handoff must not call the model"),
            ),
        ):
            patcher.start()
            self.addCleanup(patcher.stop)

    def run_cli(self, *argv):
        buffer = io.StringIO()
        with redirect_stdout(buffer):
            code = cli.main([str(item) for item in argv])
        return code, buffer.getvalue()

    def write(self, name, payload):
        path = self.folder / name
        path.write_text(json.dumps(payload), encoding="utf-8")
        return path

    def saved(self):
        (path,) = self.folder.glob("research_runs/campaigns/*/campaign.json")
        return path, CampaignReport.model_validate_json(
            path.read_text(encoding="utf-8")
        )

    def start(self, *extra):
        path = self.write("first.json", ROUND_ONE)
        return self.run_cli("campaign", "--round", path, "--simulate", *extra)

    def test_check_only_never_signs_in_or_simulates(self):
        code, output = self.run_cli(
            "campaign", "--round", self.write("first.json", ROUND_ONE)
        )
        self.assertEqual(code, 0, output)
        self.assertIn("rank(ts_mean(vec_avg(nws18_qep), 20))", output)
        self.assertIn("Nothing was simulated", output)
        self.session.assert_not_called()
        self.assertEqual(FakeExecutor.batches, [])
        self.assertFalse((self.folder / "research_runs" / "campaigns").exists())

    def test_mistakes_are_reported_before_signing_in(self):
        broken = {
            **ROUND_ONE,
            "alternatives": [],
            "candidates": [
                candidate("Good", "rank(ts_mean(nws18_qep, 20))"),
                candidate("Bad field", "rank(no_such_field)"),
            ],
        }
        code, output = self.run_cli(
            "campaign", "--round", self.write("b.json", broken), "--simulate"
        )
        self.assertEqual(code, 1)
        self.assertIn("FIX  Bad field", output)
        for change, message in (
            ({"candidate": []}, "unknown keys candidate"),
            ({"settings": {"decai": 3}}, "unknown keys decai"),
        ):
            code, output = self.run_cli(
                "campaign",
                "--round",
                self.write("c.json", {**ROUND_ONE, **change}),
                "--simulate",
            )
            self.assertEqual(code, 1)
            self.assertIn(message, output)
        self.session.assert_not_called()

    def test_rounds_pause_resume_and_keep_the_thesis(self):
        code, output = self.start()
        self.assertEqual(code, 0, output)
        path, report = self.saved()
        self.assertTrue(report.waiting_for_round)
        self.assertEqual(report.campaign.simulations_used, 2)
        self.assertEqual(report.campaign.model, "claude-test")
        self.assertTrue((path.parent / "round-1.json").is_file())
        brief = (path.parent / "round-2-brief.md").read_text(encoding="utf-8")
        self.assertIn("rank(ts_mean(vec_avg(nws18_qep), 20))", brief)
        self.assertIn("test reverse(...)", brief)
        self.assertIn("2 of 40", brief)

        code, output = self.run_cli(
            "campaign", "--resume", report.campaign.id, "--simulate"
        )
        self.assertEqual(code, 0)
        self.assertIn("Waiting for", output)
        self.assertEqual(len(FakeExecutor.batches), 1)

        FakeExecutor.sharpe = 0.8
        second = {
            "author": "claude-test",
            "candidates": [
                candidate(
                    "Slow",
                    "rank(ts_mean(nws18_qep, 60))",
                    parent="Mean",
                    variation_type="refine_promising",
                )
            ],
        }
        (path.parent / "round-2.json").write_text(json.dumps(second))
        code, output = self.run_cli(
            "campaign", "--resume", report.campaign.id, "--simulate"
        )
        self.assertEqual(code, 0, output)
        # Only what was written runs: no injected sign flip or smoothing.
        self.assertEqual(
            FakeExecutor.batches[1], ["rank(ts_mean(vec_avg(nws18_qep), 60))"]
        )
        first_id = report.rounds[0].compiled[0].candidate.id
        _, report = self.saved()
        child = report.rounds[1].compiled[0].candidate
        self.assertEqual(child.parent_candidate_id, first_id)
        self.assertEqual(child.settings.decay, 3)
        self.assertEqual(
            report.rounds[1].proposal.hypothesis.title, HYPOTHESIS["title"]
        )
        self.assertEqual(report.campaign.simulations_used, 3)
        self.assertEqual(report.campaign.best_candidate_id, child.id)
        self.assertEqual(report.current_iteration, 3)

        repeat = {"candidates": [candidate("Again", "rank(ts_mean(nws18_qep, 60))")]}
        (path.parent / "round-3.json").write_text(json.dumps(repeat))
        code, output = self.run_cli(
            "campaign", "--resume", report.campaign.id, "--simulate"
        )
        self.assertEqual(code, 1)
        self.assertIn("already tested", output)
        self.assertEqual(len(FakeExecutor.batches), 2)
        self.assertTrue(self.saved()[1].waiting_for_round)

    def test_interrupted_round_reruns_and_is_charged_once(self):
        FakeExecutor.error = RuntimeError("login expired")
        code, _ = self.start()
        self.assertEqual(code, 1)
        _, report = self.saved()
        self.assertEqual(report.campaign.status, "FAILED")
        self.assertEqual(report.reserved_simulations, 2)

        FakeExecutor.error = None
        code, output = self.run_cli(
            "campaign", "--resume", report.campaign.id, "--simulate"
        )
        self.assertEqual(code, 0, output)
        _, report = self.saved()
        self.assertEqual(len(report.rounds), 1)
        self.assertEqual(report.campaign.simulations_used, 4)
        self.assertEqual(report.reserved_simulations, 0)
        self.assertEqual(report.current_iteration, 2)

    def test_finished_campaign_cannot_be_resumed_past_its_limit(self):
        code, output = self.start("--max-total-simulations", "2")
        self.assertEqual(code, 0, output)
        _, report = self.saved()
        self.assertEqual(report.campaign.status, "BUDGET_EXHAUSTED")
        code, output = self.run_cli(
            "campaign", "--resume", report.campaign.id, "--simulate"
        )
        self.assertEqual(code, 1)
        self.assertIn("already ended", output)
        self.assertEqual(len(FakeExecutor.batches), 1)

    def test_idea_without_a_round_writes_the_first_brief(self):
        with patch.dict(os.environ, {"ALPHA_PLANNER": "handoff"}):
            code, output = self.run_cli("campaign", "An idea to write up")
        self.assertEqual(code, 0, output)
        path, report = self.saved()
        self.assertTrue((path.parent / "round-1-brief.md").is_file())
        self.session.assert_not_called()

        (path.parent / "round-1.json").write_text(json.dumps(ROUND_ONE))
        code, output = self.run_cli(
            "campaign", "--resume", path.parent, "--simulate"
        )
        self.assertEqual(code, 0, output)
        _, report = self.saved()
        self.assertEqual(report.campaign.idea, "An idea to write up")
        self.assertEqual(report.campaign.rounds_completed, 1)

    def test_automatic_mode_still_needs_a_key_and_can_take_over(self):
        code, output = self.run_cli("campaign", "An idea", "--simulate")
        self.assertEqual(code, 1)
        self.assertIn("API_KEY", output)
        for path in self.folder.glob("research_runs/campaigns/*/campaign.json"):
            path.unlink()

        self.start()
        _, report = self.saved()
        with patch.dict(os.environ, {"ALPHA_AGENT_API_KEY": "key"}), patch(
            "alpha_orchestrator.manager.AlphaResearchPlanner.plan",
            side_effect=RuntimeError("the model was called"),
        ) as plan:
            code, output = self.run_cli(
                "campaign",
                "--resume",
                report.campaign.id,
                "--planner",
                "auto",
                "--simulate",
            )
        self.assertIn("the model was called", output)
        self.assertIn(HYPOTHESIS["title"], plan.call_args.args[0])
        self.assertTrue(plan.call_args.kwargs["campaign_round"])


class ScopedFieldTests(unittest.TestCase):
    def test_same_field_cached_for_two_universes(self):
        from alpha_orchestrator.fastexpr import FastExprCompiler
        from alpha_orchestrator.handoff import load_round
        from alpha_orchestrator.models import BrainConfig

        catalog = CatalogService()
        small = [
            field.model_copy(update={"universe": "TOP1000"})
            for field in catalog.fields
            if field.id == "nws18_qep"
        ]
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "round-1.json"
            path.write_text(json.dumps(ROUND_ONE), encoding="utf-8")
            for fields in (catalog.fields + small, small + catalog.fields):
                compiler = FastExprCompiler(
                    operators=catalog.operators, fields=fields
                )
                for universe in ("TOP3000", "TOP1000"):
                    proposal, _ = load_round(
                        path,
                        config=BrainConfig(universe=universe),
                        compiler=compiler,
                    )
                    for item in proposal.candidates:
                        item, _ = compiler.repair_redundant_vector_reducers(item)
                        compiler.compile(item)


if __name__ == "__main__":
    unittest.main()
