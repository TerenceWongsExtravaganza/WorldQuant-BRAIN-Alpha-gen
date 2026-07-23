import unittest
from unittest.mock import Mock, patch

import requests

from telegram_bot import BrainTelegramBot, TelegramBotConfig, TelegramBotError


class BrainTelegramBotTests(unittest.TestCase):
    def test_transport_error_redacts_bot_token(self):
        config = TelegramBotConfig(
            token="secret-bot-token",
            chat_id="12345",
        )
        session = Mock()
        session.post.side_effect = requests.RequestException(
            "failed https://api.telegram.org/botsecret-bot-token/sendMessage"
        )
        bot = BrainTelegramBot(config, session=session)

        with self.assertRaises(TelegramBotError) as context:
            bot.send_message("test")

        self.assertNotIn(config.token, str(context.exception))
        self.assertIn("[REDACTED]", str(context.exception))

    def setUp(self):
        self.session = Mock()
        self.bot = BrainTelegramBot(
            TelegramBotConfig(
                token="test-token",
                chat_id="12345",
                request_timeout=1,
                poll_timeout=1,
            ),
            session=self.session,
        )

    def _telegram_response(self, result):
        response = Mock()
        response.raise_for_status.return_value = None
        response.json.return_value = {"ok": True, "result": result}
        return response

    def test_send_message_targets_only_configured_chat(self):
        self.session.post.return_value = self._telegram_response({"message_id": 7})

        result = self.bot.send_message("hello")

        self.assertEqual(result["message_id"], 7)
        payload = self.session.post.call_args.kwargs["json"]
        self.assertEqual(payload["chat_id"], "12345")
        self.assertEqual(payload["text"], "hello")

    def test_rejects_non_https_authentication_url(self):
        with self.assertRaises(ValueError):
            self.bot.send_authentication_link("http://example.com/auth")

    def test_confirmation_ignores_other_chats(self):
        updates = [
            {
                "update_id": 1,
                "message": {
                    "chat": {"id": 999},
                    "text": "/auth_done request-1",
                },
            },
            {
                "update_id": 2,
                "message": {
                    "chat": {"id": 12345},
                    "text": "/auth_done request-1",
                },
            },
        ]
        with patch.object(self.bot, "get_updates", return_value=updates), patch.object(
            self.bot, "send_message"
        ) as send_message:
            confirmed = self.bot.wait_for_authentication_confirmation(
                "request-1",
                timeout=2,
            )

        self.assertTrue(confirmed)
        send_message.assert_called_once()

    def test_auth_link_without_wait_uses_automatic_monitoring_message(self):
        with patch.object(self.bot, "send_message") as send_message:
            sent = self.bot.send_authentication_link(
                "https://example.com/auth",
                wait_for_confirmation=False,
            )

        self.assertTrue(sent)
        message = send_message.call_args.args[0]
        self.assertIn("continue automatically", message)
        self.assertNotIn("/auth_done", message)

    def test_auth_link_wait_uses_unique_confirmation(self):
        with patch("telegram_bot.secrets.token_urlsafe", return_value="nonce"), patch.object(
            self.bot, "send_message"
        ) as send_message, patch.object(
            self.bot,
            "wait_for_authentication_confirmation",
            return_value=True,
        ):
            confirmed = self.bot.send_authentication_link(
                "https://example.com/auth",
                wait_for_confirmation=True,
            )

        self.assertTrue(confirmed)
        self.assertIn("/auth_done nonce", send_message.call_args.args[0])


if __name__ == "__main__":
    unittest.main()
