import io
import os
import sys
import types
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

from alpha_orchestrator import cli
from alpha_orchestrator.doctor import readiness, render, run_checks


class DoctorTests(unittest.TestCase):
    def _checks(self, env: dict[str, str], *, operators=83, fields=100):
        # Windows finds the home folder through USERPROFILE.
        home = {"HOME": os.getcwd(), "USERPROFILE": os.getcwd()}
        with patch.dict(os.environ, {**home, **env}, clear=True):
            return run_checks(
                env_loaded=True,
                count_operators=lambda: operators,
                count_fields=lambda: fields,
            )

    def test_placeholder_values_are_not_treated_as_configured(self):
        checks = self._checks(
            {
                "ALPHA_AGENT_API_KEY": "replace_with_provider_api_key",
                "SUPABASE_URL": "https://your-project.supabase.co",
                "SUPABASE_SERVICE_ROLE_KEY": "replace_with_service_role_key",
            }
        )
        by_name = {check.name: check.ok for check in checks}
        self.assertFalse(by_name["Planner model key"])
        self.assertFalse(by_name["Supabase"])

    def test_readiness_follows_configuration(self):
        checks = self._checks(
            {
                "ALPHA_AGENT_API_KEY": "sk-real",
                "SUPABASE_URL": "https://abc.supabase.co",
                "SUPABASE_SERVICE_ROLE_KEY": "secret-value",
            }
        )
        self.assertTrue(all(ok for _, ok in readiness(checks)))

        no_fields = self._checks({"ALPHA_AGENT_API_KEY": "sk-real"}, fields=0)
        stages = dict(readiness(no_fields))
        self.assertFalse(stages["Plan offline (research/discover --offline)"])
        self.assertTrue(stages["Plan with live catalog (research/discover)"])
        self.assertFalse(stages["Cross-run memory and scorecards"])

    def test_render_never_prints_secret_values(self):
        checks = self._checks(
            {
                "ALPHA_AGENT_API_KEY": "sk-very-secret",
                "TELEGRAM_BOT_TOKEN": "123:telegram-secret",
                "TELEGRAM_CHAT_ID": "42",
                "SUPABASE_URL": "https://abc.supabase.co",
                "SUPABASE_SERVICE_ROLE_KEY": "service-secret",
            }
        )
        output = render(checks)
        for secret in ("sk-very-secret", "telegram-secret", "service-secret"):
            self.assertNotIn(secret, output)


class DelegatedCommandTests(unittest.TestCase):
    def setUp(self):
        # Loading a developer's real .env would leak its settings (Telegram,
        # Supabase, archive folder) into every test that runs afterwards.
        patcher = patch("alpha_orchestrator.cli.load_dotenv", return_value=False)
        patcher.start()
        self.addCleanup(patcher.stop)

    def test_utility_commands_forward_remaining_arguments(self):
        received = []
        fake = types.ModuleType("dataset_fields")
        fake.main = lambda argv: received.append(argv) or 0

        with patch.dict(sys.modules, {"dataset_fields": fake}):
            code = cli.main(["fetch-fields", "news18", "--force"])

        self.assertEqual(code, 0)
        self.assertEqual(received, [["news18", "--force"]])

    def test_every_delegated_module_exposes_main_with_argv(self):
        import importlib
        import inspect

        for module_name, _ in cli.DELEGATED_COMMANDS.values():
            module = importlib.import_module(module_name)
            self.assertIn("argv", inspect.signature(module.main).parameters)

    def test_doctor_runs_without_network(self):
        buffer = io.StringIO()
        with redirect_stdout(buffer):
            code = cli.main(["doctor"])
        self.assertEqual(code, 0)
        self.assertIn("What you can run now", buffer.getvalue())


if __name__ == "__main__":
    unittest.main()
