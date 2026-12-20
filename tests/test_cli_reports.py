import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

from alpha_orchestrator.cli import main
from alpha_orchestrator.models import (
    ResearchReport,
    ResearchRun,
    RunStatus,
)


class CliLifecycleReportTests(unittest.TestCase):
    def test_cli_applies_environment_simulation_concurrency(self):
        completed = ResearchReport(
            run=ResearchRun(
                idea="Concurrency fixture",
                status=RunStatus.VALIDATED,
            )
        )
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "concurrency-report.json"
            argv = [
                "run_alpha_research.py",
                "research",
                "Concurrency fixture",
                "--offline",
                "--output",
                str(output),
            ]
            orchestrator = Mock()
            orchestrator.plan_and_run.return_value = completed
            with (
                patch.object(sys, "argv", argv),
                patch.dict(
                    os.environ,
                    {"ALPHA_MAX_CONCURRENT_SIMULATIONS": "7"},
                    clear=False,
                ),
                patch("alpha_orchestrator.cli.load_dotenv"),
                patch(
                    "alpha_orchestrator.cli.agent_api_key_available",
                    return_value=True,
                ),
                patch(
                    "alpha_orchestrator.cli.repository_from_env",
                    return_value=Mock(),
                ),
                patch(
                    "alpha_orchestrator.cli.AlphaResearchOrchestrator",
                    return_value=orchestrator,
                ) as orchestrator_class,
            ):
                exit_code = main()

        self.assertEqual(exit_code, 0)
        policy = orchestrator_class.call_args.kwargs["policy"]
        self.assertEqual(policy.max_concurrent_simulations, 7)

    def test_failed_research_command_writes_structured_report(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "failed-report.json"
            argv = [
                "run_alpha_research.py",
                "research",
                "Test a reportable failure",
                "--offline",
                "--output",
                str(output),
            ]
            with (
                patch.object(sys, "argv", argv),
                patch("alpha_orchestrator.cli.load_dotenv"),
                patch(
                    "alpha_orchestrator.cli.agent_api_key_available",
                    return_value=True,
                ),
                patch(
                    "alpha_orchestrator.cli.repository_from_env",
                    return_value=Mock(),
                ),
                patch(
                    "alpha_orchestrator.cli."
                    "AlphaResearchOrchestrator.plan_and_run",
                    side_effect=RuntimeError("fixture planner failure"),
                ),
            ):
                exit_code = main()

            payload = json.loads(output.read_text(encoding="utf-8"))

        self.assertEqual(exit_code, 1)
        self.assertEqual(payload["run"]["status"], "FAILED")
        self.assertEqual(payload["run"]["error"], "fixture planner failure")
        self.assertEqual(payload["failure_phase"], "setup")
        self.assertEqual(payload["error_type"], "RuntimeError")
        self.assertTrue(payload["partial"])
        self.assertIsNotNone(payload["report_generated_at"])

    def test_completed_research_command_writes_report(self):
        completed = ResearchReport(
            run=ResearchRun(
                idea="Completed fixture",
                status=RunStatus.VALIDATED,
            )
        )
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "completed-report.json"
            argv = [
                "run_alpha_research.py",
                "research",
                "Completed fixture",
                "--offline",
                "--output",
                str(output),
            ]
            with (
                patch.object(sys, "argv", argv),
                patch("alpha_orchestrator.cli.load_dotenv"),
                patch(
                    "alpha_orchestrator.cli.agent_api_key_available",
                    return_value=True,
                ),
                patch(
                    "alpha_orchestrator.cli.repository_from_env",
                    return_value=Mock(),
                ),
                patch(
                    "alpha_orchestrator.cli."
                    "AlphaResearchOrchestrator.plan_and_run",
                    return_value=completed,
                ),
            ):
                exit_code = main()

            payload = json.loads(output.read_text(encoding="utf-8"))

        self.assertEqual(exit_code, 0)
        self.assertEqual(payload["run"]["status"], "VALIDATED")
        self.assertFalse(payload["partial"])
        self.assertIsNotNone(payload["report_generated_at"])

    def test_failed_campaign_command_writes_campaign_report(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "failed-campaign.json"
            argv = [
                "run_alpha_research.py",
                "campaign",
                "Test campaign reporting",
                "--simulate",
                "--offline",
                "--output",
                str(output),
            ]
            with (
                patch.object(sys, "argv", argv),
                patch("alpha_orchestrator.cli.load_dotenv"),
                patch(
                    "alpha_orchestrator.cli.agent_api_key_available",
                    return_value=True,
                ),
                patch(
                    "alpha_orchestrator.cli.repository_from_env",
                    return_value=Mock(),
                ),
                patch(
                    "alpha_orchestrator.cli."
                    "AlphaResearchOrchestrator.run_campaign",
                    side_effect=RuntimeError("fixture campaign failure"),
                ),
            ):
                exit_code = main()

            payload = json.loads(output.read_text(encoding="utf-8"))

        self.assertEqual(exit_code, 1)
        self.assertEqual(payload["campaign"]["status"], "FAILED")
        self.assertEqual(
            payload["campaign"]["error"],
            "fixture campaign failure",
        )
        self.assertEqual(payload["failure_phase"], "setup")
        self.assertTrue(payload["partial"])
        self.assertIsNotNone(payload["report_generated_at"])

    def test_missing_api_key_still_writes_preflight_report(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "preflight-report.json"
            argv = [
                "run_alpha_research.py",
                "discover",
                "--offline",
                "--output",
                str(output),
            ]
            with (
                patch.object(sys, "argv", argv),
                patch("alpha_orchestrator.cli.load_dotenv"),
                patch(
                    "alpha_orchestrator.cli.agent_api_key_available",
                    return_value=False,
                ),
            ):
                exit_code = main()

            payload = json.loads(output.read_text(encoding="utf-8"))

        self.assertEqual(exit_code, 1)
        self.assertEqual(payload["run"]["status"], "FAILED")
        self.assertEqual(payload["failure_phase"], "preflight")
        self.assertIn("API_KEY", payload["run"]["error"])


if __name__ == "__main__":
    unittest.main()
