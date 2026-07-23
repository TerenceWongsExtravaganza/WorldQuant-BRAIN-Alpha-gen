"""Durable research counters and best-effort Telegram progress notifications."""

from __future__ import annotations

import logging
import os
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from typing import Callable

from telegram_bot import BrainTelegramBot, TelegramBotConfig

from .models import GenerationCounters, NotificationCheckpoint
from .repository import ResearchRepository


logger = logging.getLogger(__name__)
TELEGRAM_PROGRESS_CHANNEL = "telegram:research-progress"


def _environment_flag(name: str, default: bool) -> bool:
    value = os.environ.get(name)
    if value is None:
        return default
    return value.strip().lower() not in {"0", "false", "no", "off", ""}


def _positive_environment_integer(name: str, default: int) -> int:
    raw_value = os.environ.get(name, "").strip()
    if not raw_value:
        return default
    value = int(raw_value)
    if value <= 0:
        raise ValueError(f"{name} must be greater than zero")
    return value


@dataclass(frozen=True)
class ProgressNotificationPolicy:
    """Cadence for count-based and time-based progress delivery."""

    enabled: bool
    every_simulations: int = 10
    min_interval_seconds: int = 3600
    channel: str = TELEGRAM_PROGRESS_CHANNEL

    @classmethod
    def from_env(cls) -> "ProgressNotificationPolicy":
        telegram_configured = bool(
            os.environ.get("TELEGRAM_BOT_TOKEN", "").strip()
            and os.environ.get("TELEGRAM_CHAT_ID", "").strip()
        )
        return cls(
            enabled=_environment_flag(
                "ALPHA_PROGRESS_TELEGRAM_ENABLED",
                telegram_configured,
            ),
            every_simulations=_positive_environment_integer(
                "ALPHA_PROGRESS_NOTIFY_EVERY_SIMULATIONS",
                10,
            ),
            min_interval_seconds=_positive_environment_integer(
                "ALPHA_PROGRESS_NOTIFY_MIN_INTERVAL_SECONDS",
                3600,
            ),
        )


class ResearchProgressNotifier:
    """Send progress only when due and checkpoint only after delivery."""

    def __init__(
        self,
        repository: ResearchRepository,
        *,
        policy: ProgressNotificationPolicy | None = None,
        bot_factory: Callable[[], BrainTelegramBot] | None = None,
        clock: Callable[[], datetime] | None = None,
    ) -> None:
        self.repository = repository
        self.policy = policy or ProgressNotificationPolicy.from_env()
        self.bot_factory = bot_factory or (
            lambda: BrainTelegramBot(TelegramBotConfig.from_env())
        )
        self.clock = clock or (lambda: datetime.now(timezone.utc))

    @classmethod
    def from_env(cls, repository: ResearchRepository) -> "ResearchProgressNotifier":
        return cls(repository, policy=ProgressNotificationPolicy.from_env())

    def maybe_notify(self, *, force: bool = False) -> bool:
        """Return True only when a Telegram progress message was delivered."""

        if not self.policy.enabled and not force:
            return False

        try:
            counters = self.repository.get_generation_counters()
            checkpoint = self.repository.get_notification_checkpoint(
                self.policy.channel
            )
            now = self.clock()
            if not self._is_due(counters, checkpoint, now, force=force):
                return False

            result = self.bot_factory().send_message(
                self._format_message(counters, checkpoint)
            )
            message_id = result.get("message_id")
            self.repository.save_notification_checkpoint(
                NotificationCheckpoint(
                    channel=self.policy.channel,
                    last_notified_simulations=counters.total_simulations,
                    last_notified_alphas=counters.generated_alphas,
                    notified_at=now,
                    telegram_message_id=(
                        message_id if isinstance(message_id, int) else None
                    ),
                )
            )
            return True
        except Exception as exc:
            logger.warning("Could not send research progress to Telegram: %s", exc)
            return False

    def _is_due(
        self,
        counters: GenerationCounters,
        checkpoint: NotificationCheckpoint | None,
        now: datetime,
        *,
        force: bool,
    ) -> bool:
        if force:
            return True
        if counters.total_simulations <= 0:
            return False
        if checkpoint is None:
            return True

        new_simulations = (
            counters.total_simulations - checkpoint.last_notified_simulations
        )
        if new_simulations <= 0:
            return False
        if new_simulations >= self.policy.every_simulations:
            return True
        return now >= checkpoint.notified_at + timedelta(
            seconds=self.policy.min_interval_seconds
        )

    @staticmethod
    def _format_message(
        counters: GenerationCounters,
        checkpoint: NotificationCheckpoint | None,
    ) -> str:
        previous_simulations = (
            checkpoint.last_notified_simulations if checkpoint else 0
        )
        previous_alphas = checkpoint.last_notified_alphas if checkpoint else 0
        simulation_delta = max(
            0,
            counters.total_simulations - previous_simulations,
        )
        alpha_delta = max(0, counters.generated_alphas - previous_alphas)
        last_generated = (
            counters.last_generated_at.astimezone(timezone.utc).strftime(
                "%Y-%m-%d %H:%M UTC"
            )
            if counters.last_generated_at
            else "not recorded"
        )
        return (
            "ACE research progress\n\n"
            f"Simulations generated: {counters.total_simulations} "
            f"(+{simulation_delta})\n"
            f"Alphas generated: {counters.generated_alphas} (+{alpha_delta})\n"
            f"Research runs represented: {counters.research_runs}\n"
            f"Last generation: {last_generated}"
        )

