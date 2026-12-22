import os
import stat
import sys
import tempfile
import types
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

import requests


# The persistence helpers do not use pandas. Stub optional imports only when
# this focused test is run in an interpreter without the full ACE requirements.
try:
    import pandas  # noqa: F401
except ModuleNotFoundError:
    pandas_stub = types.ModuleType("pandas")
    pandas_stub.DataFrame = type("DataFrame", (), {})
    sys.modules["pandas"] = pandas_stub

try:
    import tqdm  # noqa: F401
except ModuleNotFoundError:
    tqdm_stub = types.ModuleType("tqdm")
    tqdm_stub.tqdm = lambda *args, **kwargs: None
    sys.modules["tqdm"] = tqdm_stub

try:
    import helpful_functions  # noqa: F401
except (ImportError, ModuleNotFoundError):
    helpers_stub = types.ModuleType("helpful_functions")
    helpers_stub.expand_dict_columns = lambda value: value
    helpers_stub.save_pnl = Mock()
    helpers_stub.save_simulation_result = Mock()
    helpers_stub.save_yearly_stats = Mock()
    sys.modules["helpful_functions"] = helpers_stub

import ace_lib as ace


class SessionPersistenceTests(unittest.TestCase):
    def test_documentation_placeholder_uses_secure_default_session_path(self):
        with patch.dict(
            os.environ,
            {
                "BRAIN_SESSION_FILE": (
                    "/absolute/private/path/brain-session.json"
                )
            },
            clear=False,
        ):
            session_file = ace.get_session_file_path()

        self.assertEqual(session_file, Path(ace.DEFAULT_SESSION_FILE))

    def test_round_trip_cookie_file_has_private_permissions(self):
        with tempfile.TemporaryDirectory() as directory:
            session_file = Path(directory) / "brain-session.json"
            original = requests.Session()
            original.cookies.set(
                "t",
                "session-token",
                domain="api.worldquantbrain.com",
                path="/",
                secure=True,
            )

            with patch.dict(
                os.environ,
                {"BRAIN_SESSION_FILE": str(session_file)},
                clear=False,
            ):
                saved_path = ace.save_session_state(original)
                restored = requests.Session()
                loaded = ace.load_session_state(restored)

            self.assertEqual(saved_path, session_file)
            self.assertTrue(loaded)
            self.assertEqual(restored.cookies.get("t"), "session-token")
            if os.name != "nt":  # Windows has no owner-only mode bits.
                self.assertEqual(stat.S_IMODE(session_file.stat().st_mode), 0o600)

    def test_start_session_reuses_valid_saved_session(self):
        session = requests.Session()
        with patch.object(ace, "SingleSession", return_value=session), patch.object(
            ace, "load_session_state", return_value=True
        ), patch.object(
            ace, "check_session_timeout", return_value=3600
        ), patch.object(
            ace, "get_credentials"
        ) as get_credentials:
            result = ace.start_session()

        self.assertIs(result, session)
        get_credentials.assert_not_called()

    def test_force_relogin_skips_saved_session(self):
        session = requests.Session()
        response = Mock(status_code=200)
        response.json.return_value = {}
        response.raise_for_status.return_value = None
        session.post = Mock(return_value=response)

        with patch.object(ace, "SingleSession", return_value=session), patch.object(
            ace, "load_session_state"
        ) as load_state, patch.object(
            ace, "clear_session_state"
        ), patch.object(
            ace, "get_credentials", return_value=("email", "password")
        ), patch.object(
            ace, "save_session_state"
        ):
            ace.start_session(force_relogin=True)

        load_state.assert_not_called()
        session.post.assert_called_once()

    def test_persona_link_is_sent_to_telegram_and_polled(self):
        session = Mock()
        session.post.return_value = Mock(status_code=201, headers={})
        challenge = Mock(
            url="https://api.worldquantbrain.com/authentication",
            headers={"Location": "/authentication/persona/abc"},
        )
        bot = Mock()

        with patch.object(ace, "_create_telegram_auth_bot", return_value=bot):
            ace._complete_persona_authentication(session, challenge)

        bot.send_authentication_link.assert_called_once_with(
            "https://api.worldquantbrain.com/authentication/persona/abc",
            wait_for_confirmation=False,
        )
        session.post.assert_called_once_with(
            "https://api.worldquantbrain.com/authentication/persona/abc"
        )
        bot.send_message.assert_called_once()

    def test_persona_telegram_failure_falls_back_to_terminal(self):
        session = Mock()
        session.post.return_value = Mock(status_code=201, headers={})
        challenge = Mock(
            url="https://api.worldquantbrain.com/authentication",
            headers={"Location": "/authentication/persona/abc"},
        )
        bot = Mock()
        bot.send_authentication_link.side_effect = RuntimeError("Telegram unavailable")

        with patch.object(
            ace, "_create_telegram_auth_bot", return_value=bot
        ), patch("builtins.input", return_value=""), patch("builtins.print"):
            ace._complete_persona_authentication(session, challenge)

        session.post.assert_called_once()


if __name__ == "__main__":
    unittest.main()


class SessionTimeoutCheckTests(unittest.TestCase):
    def test_rate_limited_check_is_retried_not_treated_as_expired(self):
        import ace_lib as ace

        class Response:
            def __init__(self, status, body, headers=None):
                self.status_code = status
                self._body = body
                self.headers = headers or {}

            def json(self):
                if self._body is None:
                    raise ValueError("no json")
                return self._body

        answers = [
            Response(429, None, {"Retry-After": "1"}),
            Response(200, {"token": {"expiry": 9000}}),
        ]

        class Session:
            def get(self, url):
                return answers.pop(0)

        with patch.object(ace.time, "sleep"):
            self.assertEqual(ace.check_session_timeout(Session()), 9000)

    def test_unauthorized_means_expired(self):
        import ace_lib as ace

        class Session:
            def get(self, url):
                return type("R", (), {"status_code": 401, "headers": {}})()

        self.assertEqual(ace.check_session_timeout(Session()), 0)


class SessionExpiryCacheTests(unittest.TestCase):
    def test_known_expiry_is_reused_instead_of_asking_each_time(self):
        import threading

        import ace_lib as ace

        class Session:
            calls = 0
            _lock = threading.Lock()

            def get_relogin_lock(self):
                return self._lock

        session = Session()
        with patch.object(ace, "check_session_timeout", return_value=3600) as check:
            for _ in range(50):
                ace.check_session_and_relogin(session)
        self.assertEqual(check.call_count, 1)

    def test_repeated_204_means_logged_out(self):
        import ace_lib as ace

        class Session:
            def get(self, url):
                return type("R", (), {"status_code": 204, "headers": {}})()

        with patch.object(ace.time, "sleep"):
            self.assertEqual(ace.check_session_timeout(Session()), 0)
