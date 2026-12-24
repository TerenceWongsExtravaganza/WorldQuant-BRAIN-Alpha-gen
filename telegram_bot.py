"""Telegram notifications for the WorldQuant BRAIN automation workflow.

The module deliberately uses Telegram's HTTPS Bot API directly so it only
depends on ``requests``, which is already required by ACE.
"""

from __future__ import annotations

import argparse
import logging
import os
import secrets
import time
from dataclasses import dataclass
from typing import Any, Optional
from urllib.parse import urlparse

import requests


LOGGER = logging.getLogger("brain_telegram_bot")
DEFAULT_TELEGRAM_API_BASE = "https://api.telegram.org"


class TelegramBotError(RuntimeError):
    """Raised when Telegram rejects a request or returns an invalid response."""


@dataclass(frozen=True)
class TelegramBotConfig:
    """Configuration loaded from environment variables."""

    token: str
    chat_id: str
    api_base: str = DEFAULT_TELEGRAM_API_BASE
    request_timeout: float = 40.0
    poll_timeout: int = 30

    @classmethod
    def from_env(cls) -> "TelegramBotConfig":
        token = os.environ.get("TELEGRAM_BOT_TOKEN", "").strip()
        chat_id = os.environ.get("TELEGRAM_CHAT_ID", "").strip()
        api_base = os.environ.get("TELEGRAM_API_BASE", DEFAULT_TELEGRAM_API_BASE).rstrip("/")

        missing = [
            name
            for name, value in (
                ("TELEGRAM_BOT_TOKEN", token),
                ("TELEGRAM_CHAT_ID", chat_id),
            )
            if not value
        ]
        if missing:
            raise TelegramBotError(
                "Missing required environment variable(s): " + ", ".join(missing)
            )

        return cls(token=token, chat_id=chat_id, api_base=api_base)


class BrainTelegramBot:
    """Small Telegram client restricted to one owner chat."""

    def __init__(
        self,
        config: TelegramBotConfig,
        session: Optional[requests.Session] = None,
    ) -> None:
        self.config = config
        self.session = session or requests.Session()
        self._updates_offset: Optional[int] = None

    def _api_url(self, method: str) -> str:
        return f"{self.config.api_base}/bot{self.config.token}/{method}"

    def _call(
        self,
        method: str,
        payload: Optional[dict[str, Any]] = None,
        *,
        timeout: Optional[float] = None,
    ) -> Any:
        try:
            response = self.session.post(
                self._api_url(method),
                json=payload or {},
                timeout=timeout or self.config.request_timeout,
            )
            response.raise_for_status()
            body = response.json()
        except (requests.RequestException, ValueError) as exc:
            safe_error = str(exc).replace(self.config.token, "[REDACTED]")
            raise TelegramBotError(
                f"Telegram {method} request failed: {safe_error}"
            ) from exc

        if not body.get("ok"):
            description = body.get("description", "unknown Telegram API error")
            raise TelegramBotError(f"Telegram {method} failed: {description}")
        return body.get("result")

    def check_connection(self) -> dict[str, Any]:
        """Validate the bot token and return Telegram's bot profile."""

        result = self._call("getMe")
        if not isinstance(result, dict):
            raise TelegramBotError("Telegram getMe returned an unexpected response")
        return result

    def send_message(self, text: str, *, disable_preview: bool = False) -> dict[str, Any]:
        """Send a plain-text message to the configured owner chat."""

        result = self._call(
            "sendMessage",
            {
                "chat_id": self.config.chat_id,
                "text": text,
                "disable_web_page_preview": disable_preview,
            },
        )
        if not isinstance(result, dict):
            raise TelegramBotError("Telegram sendMessage returned an unexpected response")
        return result

    def send_authentication_link(
        self,
        authentication_url: str,
        *,
        wait_for_confirmation: bool = False,
        confirmation_timeout: float = 600.0,
    ) -> bool:
        """Send a BRAIN authentication URL and optionally await owner confirmation.

        The confirmation command contains a random request identifier, preventing
        an old ``/auth_done`` update from confirming a newer authentication attempt.
        """

        parsed = urlparse(authentication_url)
        if parsed.scheme != "https" or not parsed.netloc:
            raise ValueError("authentication_url must be a valid HTTPS URL")

        if not wait_for_confirmation:
            self.send_message(
                "WorldQuant BRAIN authentication is required.\n\n"
                f"Open this link and complete verification:\n{authentication_url}\n\n"
                "ACE is monitoring the authentication status and will continue "
                "automatically when verification is complete."
            )
            return True

        request_id = secrets.token_urlsafe(8)
        self.send_message(
            "WorldQuant BRAIN authentication is required.\n\n"
            f"Open this link and complete verification:\n{authentication_url}\n\n"
            "When finished, reply with:\n"
            f"/auth_done {request_id}"
        )
        return self.wait_for_authentication_confirmation(
            request_id,
            timeout=confirmation_timeout,
        )

    def get_updates(self, *, long_poll_timeout: Optional[int] = None) -> list[dict[str, Any]]:
        """Fetch new updates and advance the local update offset."""

        poll_timeout = (
            self.config.poll_timeout if long_poll_timeout is None else long_poll_timeout
        )
        payload: dict[str, Any] = {
            "timeout": max(0, poll_timeout),
            "allowed_updates": ["message"],
        }
        if self._updates_offset is not None:
            payload["offset"] = self._updates_offset

        result = self._call(
            "getUpdates",
            payload,
            timeout=max(self.config.request_timeout, poll_timeout + 10),
        )
        if not isinstance(result, list):
            raise TelegramBotError("Telegram getUpdates returned an unexpected response")

        for update in result:
            update_id = update.get("update_id")
            if isinstance(update_id, int):
                next_offset = update_id + 1
                self._updates_offset = max(self._updates_offset or next_offset, next_offset)
        return result

    def wait_for_authentication_confirmation(
        self,
        request_id: str,
        *,
        timeout: float = 600.0,
    ) -> bool:
        """Wait until the configured owner sends the matching confirmation command."""

        if timeout <= 0:
            raise ValueError("timeout must be greater than zero")

        expected_command = f"/auth_done {request_id}"
        deadline = time.monotonic() + timeout

        while time.monotonic() < deadline:
            remaining = deadline - time.monotonic()
            poll_timeout = min(self.config.poll_timeout, max(1, int(remaining)))
            for update in self.get_updates(long_poll_timeout=poll_timeout):
                message = update.get("message") or {}
                incoming_chat_id = str((message.get("chat") or {}).get("id", ""))
                text = str(message.get("text", "")).strip()

                # Ignore every chat except the explicitly configured owner chat.
                if incoming_chat_id != self.config.chat_id:
                    continue

                # Telegram may append "@bot_username" to commands in group chats.
                command, _, argument = text.partition(" ")
                command = command.split("@", 1)[0]
                normalized = f"{command} {argument.strip()}".strip()

                if normalized == expected_command:
                    self.send_message(
                        "Authentication confirmation received. "
                        "The BRAIN automation will continue."
                    )
                    return True

        self.send_message(
            "BRAIN authentication confirmation timed out. "
            "A new authentication link will be required."
        )
        return False


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Telegram helper for WorldQuant BRAIN automation"
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    subparsers.add_parser("check", help="validate the bot token")

    send_parser = subparsers.add_parser("send", help="send a plain-text message")
    send_parser.add_argument("message")

    auth_parser = subparsers.add_parser(
        "send-auth-link",
        help="send a BRAIN authentication link",
    )
    auth_parser.add_argument("url")
    auth_parser.add_argument(
        "--wait",
        action="store_true",
        help="wait for the matching /auth_done command",
    )
    auth_parser.add_argument(
        "--timeout",
        type=float,
        default=600.0,
        help="confirmation timeout in seconds (default: 600)",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
    args = _build_parser().parse_args(argv)

    try:
        bot = BrainTelegramBot(TelegramBotConfig.from_env())
        if args.command == "check":
            profile = bot.check_connection()
            username = profile.get("username", "<unknown>")
            print(f"Telegram bot connected: @{username}")
        elif args.command == "send":
            bot.send_message(args.message)
            print("Message sent.")
        elif args.command == "send-auth-link":
            confirmed = bot.send_authentication_link(
                args.url,
                wait_for_confirmation=args.wait,
                confirmation_timeout=args.timeout,
            )
            if not args.wait:
                print("Authentication link sent.")
            else:
                print("Authentication confirmed." if confirmed else "Confirmation timed out.")
            return 0 if confirmed else 1
    except (TelegramBotError, ValueError) as exc:
        LOGGER.error("%s", exc)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
