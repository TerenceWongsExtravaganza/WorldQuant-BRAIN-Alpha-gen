"""Durable research counters and best-effort Telegram progress notifications."""

from __future__ import annotations

import logging
import os
import sys
import threading
from dataclasses import dataclass, replace
from datetime import datetime, timedelta, timezone
from typing import Any, Callable, TextIO

from telegram_bot import BrainTelegramBot, TelegramBotConfig

from .models import GenerationCounters, NotificationCheckpoint
from .repository import ResearchRepository


logger = logging.getLogger(__name__)
TELEGRAM_PROGRESS_CHANNEL = "telegram:research-progress"
TERMINAL_BAR_WIDTH = 24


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


@dataclass(frozen=True)
class LiveProgressPolicy:
    """Terminal and Telegram cadence for one active research workflow."""

    telegram_enabled: bool
    terminal_enabled: bool = True
    interval_seconds: int = 1800
    refresh_seconds: float = 1.0

    @classmethod
    def from_env(cls) -> "LiveProgressPolicy":
        telegram_configured = bool(
            os.environ.get("TELEGRAM_BOT_TOKEN", "").strip()
            and os.environ.get("TELEGRAM_CHAT_ID", "").strip()
        )
        return cls(
            telegram_enabled=_environment_flag(
                "ALPHA_RUN_PROGRESS_TELEGRAM_ENABLED",
                telegram_configured,
            ),
            terminal_enabled=_environment_flag(
                "ALPHA_RUN_PROGRESS_TERMINAL_ENABLED",
                True,
            ),
            interval_seconds=_positive_environment_integer(
                "ALPHA_RUN_PROGRESS_INTERVAL_SECONDS",
                1800,
            ),
        )


@dataclass
class RunProgressSnapshot:
    label: str
    run_id: str | None
    phase: str
    detail: str
    started_at: datetime
    updated_at: datetime
    candidates_total: int = 0
    candidates_completed: int = 0
    simulations_total: int = 0
    simulations_completed: int = 0
    statistics_completed: int = 0
    evaluations_completed: int = 0
    alphas_generated: int = 0
    accepted: int = 0


class LiveResearchProgressReporter:
    """Render live terminal progress and send periodic Telegram heartbeats."""

    def __init__(
        self,
        *,
        policy: LiveProgressPolicy | None = None,
        bot_factory: Callable[[], BrainTelegramBot] | None = None,
        clock: Callable[[], datetime] | None = None,
        stream: TextIO | None = None,
        terminal_interactive: bool | None = None,
        start_background: bool = True,
    ) -> None:
        self.policy = policy or LiveProgressPolicy.from_env()
        self.bot_factory = bot_factory or (
            lambda: BrainTelegramBot(TelegramBotConfig.from_env())
        )
        self.clock = clock or (lambda: datetime.now(timezone.utc))
        self.stream = stream or sys.stderr
        self.terminal_interactive = (
            bool(getattr(self.stream, "isatty", lambda: False)())
            if terminal_interactive is None
            else terminal_interactive
        )
        self.start_background = start_background
        self._lock = threading.RLock()
        self._stop_event = threading.Event()
        self._thread: threading.Thread | None = None
        self._snapshot: RunProgressSnapshot | None = None
        self._last_telegram_at: datetime | None = None
        self._last_terminal_length = 0

    @classmethod
    def from_env(cls) -> "LiveResearchProgressReporter":
        return cls(policy=LiveProgressPolicy.from_env())

    @property
    def active(self) -> bool:
        with self._lock:
            return self._snapshot is not None

    @property
    def snapshot(self) -> RunProgressSnapshot | None:
        with self._lock:
            return replace(self._snapshot) if self._snapshot else None

    def start(
        self,
        label: str,
        *,
        run_id: str | None = None,
        phase: str = "planning",
        detail: str = "Creating and grounding the hypothesis",
    ) -> None:
        now = self.clock()
        with self._lock:
            if self._snapshot is not None:
                return
            self._snapshot = RunProgressSnapshot(
                label=label,
                run_id=run_id,
                phase=phase,
                detail=detail,
                started_at=now,
                updated_at=now,
            )
            self._stop_event.clear()
        self._render_terminal()
        self._send_telegram()
        if self.start_background and (
            self.policy.telegram_enabled
            or (
                self.policy.terminal_enabled
                and self.terminal_interactive
            )
        ):
            self._thread = threading.Thread(
                target=self._background_loop,
                name="research-progress-heartbeat",
                daemon=True,
            )
            self._thread.start()

    def update(
        self,
        *,
        phase: str | None = None,
        detail: str | None = None,
        run_id: str | None = None,
        **values: Any,
    ) -> None:
        with self._lock:
            if self._snapshot is None:
                return
            if phase is not None:
                self._snapshot.phase = phase
            if detail is not None:
                self._snapshot.detail = detail
            if run_id is not None:
                self._snapshot.run_id = run_id
            for name, value in values.items():
                if hasattr(self._snapshot, name) and value is not None:
                    setattr(self._snapshot, name, value)
            self._snapshot.updated_at = self.clock()
        self._render_terminal()

    def heartbeat_once(self) -> bool:
        """Render once and send Telegram only when the interval is due."""

        self._render_terminal()
        with self._lock:
            if self._snapshot is None:
                return False
            now = self.clock()
            due = (
                self._last_telegram_at is None
                or now
                >= self._last_telegram_at
                + timedelta(seconds=self.policy.interval_seconds)
            )
        return self._send_telegram() if due else False

    def complete(self, detail: str = "Research workflow completed") -> None:
        self.update(phase="completed", detail=detail)
        self._send_telegram()
        self._finish_terminal()
        self._stop()

    def fail(self, error: str) -> None:
        self.update(phase="failed", detail=error[:500])
        self._send_telegram()
        self._finish_terminal()
        self._stop()

    def _stop(self) -> None:
        self._stop_event.set()
        thread = self._thread
        if thread and thread is not threading.current_thread():
            thread.join(timeout=2.0)
        with self._lock:
            self._thread = None
            self._snapshot = None

    def _background_loop(self) -> None:
        while not self._stop_event.wait(self.policy.refresh_seconds):
            self.heartbeat_once()

    def _send_telegram(self) -> bool:
        if not self.policy.telegram_enabled:
            return False
        snapshot = self.snapshot
        if snapshot is None:
            return False
        attempted_at = self.clock()
        try:
            self.bot_factory().send_message(
                self._format_telegram(snapshot)
            )
            return True
        except Exception as exc:
            logger.warning(
                "Could not send live research progress to Telegram: %s",
                exc,
            )
            return False
        finally:
            with self._lock:
                self._last_telegram_at = attempted_at

    def _render_terminal(self) -> None:
        if not (
            self.policy.terminal_enabled and self.terminal_interactive
        ):
            return
        snapshot = self.snapshot
        if snapshot is None:
            return
        line = self._format_terminal(snapshot)
        padding = " " * max(0, self._last_terminal_length - len(line))
        self.stream.write("\r" + line + padding)
        self.stream.flush()
        self._last_terminal_length = len(line)

    def _finish_terminal(self) -> None:
        if self.policy.terminal_enabled and self.terminal_interactive:
            self.stream.write("\n")
            self.stream.flush()
            self._last_terminal_length = 0

    def _format_terminal(self, snapshot: RunProgressSnapshot) -> str:
        completed, total = self._phase_counts(snapshot)
        elapsed = self.clock() - snapshot.started_at
        elapsed_text = self._format_elapsed(elapsed.total_seconds())
        if total > 0:
            fraction = min(max(completed / total, 0.0), 1.0)
            filled = int(TERMINAL_BAR_WIDTH * fraction)
            bar = "#" * filled + "-" * (TERMINAL_BAR_WIDTH - filled)
            progress = (
                f"[{bar}] {completed}/{total} {fraction:>4.0%}"
            )
        else:
            spinner = "|/-\\"[int(max(elapsed.total_seconds(), 0)) % 4]
            progress = spinner
        return (
            f"{snapshot.phase.capitalize():<11} {progress} "
            f"elapsed {elapsed_text} | {snapshot.detail}"
        )

    @staticmethod
    def _phase_counts(snapshot: RunProgressSnapshot) -> tuple[int, int]:
        if snapshot.phase == "compiling":
            return snapshot.candidates_completed, snapshot.candidates_total
        if snapshot.phase in {"simulating", "evaluating"}:
            if snapshot.phase == "evaluating":
                return (
                    snapshot.evaluations_completed,
                    snapshot.simulations_total,
                )
            if (
                snapshot.detail.lower().startswith("retrieving")
                and snapshot.statistics_completed
                < snapshot.simulations_total
            ):
                return (
                    snapshot.statistics_completed,
                    snapshot.simulations_total,
                )
            return (
                snapshot.simulations_completed,
                snapshot.simulations_total,
            )
        return 0, 0

    @staticmethod
    def _format_elapsed(seconds: float) -> str:
        total = max(0, int(seconds))
        hours, remainder = divmod(total, 3600)
        minutes, seconds = divmod(remainder, 60)
        return f"{hours:02d}:{minutes:02d}:{seconds:02d}"

    def _format_telegram(self, snapshot: RunProgressSnapshot) -> str:
        elapsed = self.clock() - snapshot.started_at
        run_label = snapshot.run_id or "pending"
        return (
            "ACE live research progress\n\n"
            f"Phase: {snapshot.phase.capitalize()}\n"
            f"Elapsed: {self._format_elapsed(elapsed.total_seconds())}\n"
            f"Candidates: {snapshot.candidates_completed} / "
            f"{snapshot.candidates_total}\n"
            f"Simulations: {snapshot.simulations_completed} / "
            f"{snapshot.simulations_total}\n"
            f"Statistics: {snapshot.statistics_completed} / "
            f"{snapshot.simulations_total}\n"
            f"Evaluations: {snapshot.evaluations_completed} / "
            f"{snapshot.simulations_total}\n"
            f"Alphas generated: {snapshot.alphas_generated}\n"
            f"Accepted: {snapshot.accepted}\n"
            f"Latest activity: {snapshot.detail}\n"
            f"Run: {run_label}\n"
            f"Research: {snapshot.label[:200]}"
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

