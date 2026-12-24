import io
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest.mock import patch

from alpha_orchestrator.models import (
    GenerationCounters,
    NotificationCheckpoint,
    SimulationOutcome,
)
from alpha_orchestrator.progress import (
    LiveProgressPolicy,
    LiveResearchProgressReporter,
    ProgressNotificationPolicy,
    ResearchProgressNotifier,
)
from alpha_orchestrator.repository import JsonlRepository
from alpha_orchestrator.repository import RawArchiveReference


class _MemoryRepository:
    def __init__(self, counters):
        self.counters = counters
        self.checkpoint = None
        self.saved_checkpoints = []

    def get_generation_counters(self):
        return self.counters

    def get_notification_checkpoint(self, channel):
        return self.checkpoint

    def save_notification_checkpoint(self, checkpoint):
        self.checkpoint = checkpoint
        self.saved_checkpoints.append(checkpoint)


class _Bot:
    def __init__(self, *, fail=False):
        self.fail = fail
        self.messages = []

    def send_message(self, text):
        self.messages.append(text)
        if self.fail:
            raise RuntimeError("temporary Telegram failure")
        return {"message_id": 77}


class ProgressNotificationTests(unittest.TestCase):
    def test_multi_simulation_reports_execution_and_statistics_progress(self):
        import ace_lib

        payloads = [
            {
                "type": "REGULAR",
                "settings": {},
                "regular": f"rank(field_{index})",
            }
            for index in range(3)
        ]
        updates = []

        def simulate_batch(session, batch):
            return [
                {
                    "alpha_id": f"alpha-{item['regular']}",
                    "simulate_data": item,
                }
                for item in batch
            ]

        def get_stats(session, alpha_id, simulate_data, **config):
            return {
                "alpha_id": alpha_id,
                "simulate_data": simulate_data,
            }

        with patch(
            "ace_lib.simulate_multi_alpha",
            side_effect=simulate_batch,
        ), patch(
            "ace_lib.get_specified_alpha_stats",
            side_effect=get_stats,
        ):
            results = ace_lib.simulate_alpha_list_multi(
                object(),
                payloads,
                limit_of_concurrent_simulations=2,
                limit_of_multi_simulations=2,
                progress_callback=lambda stage, completed, total: updates.append(
                    (stage, completed, total)
                ),
                show_progress=False,
            )

        self.assertEqual(len(results), 3)
        self.assertIn(("simulation", 3, 3), updates)
        self.assertIn(("statistics", 3, 3), updates)

    def test_live_progress_heartbeats_every_thirty_minutes(self):
        now = [datetime(2026, 7, 23, 10, tzinfo=timezone.utc)]
        bot = _Bot()
        stream = io.StringIO()
        reporter = LiveResearchProgressReporter(
            policy=LiveProgressPolicy(
                telegram_enabled=True,
                terminal_enabled=True,
                interval_seconds=1800,
            ),
            bot_factory=lambda: bot,
            clock=lambda: now[0],
            stream=stream,
            terminal_interactive=True,
            start_background=False,
        )

        reporter.start(
            "News sentiment reversal",
            run_id="run-1",
        )
        self.assertEqual(len(bot.messages), 1)

        now[0] += timedelta(minutes=29)
        self.assertFalse(reporter.heartbeat_once())
        self.assertEqual(len(bot.messages), 1)

        reporter.update(
            phase="simulating",
            detail="Running BRAIN simulations",
            simulations_total=8,
            simulations_completed=4,
        )
        now[0] += timedelta(minutes=1)
        self.assertTrue(reporter.heartbeat_once())
        self.assertEqual(len(bot.messages), 2)
        self.assertIn("Simulations: 4 / 8", bot.messages[-1])
        self.assertIn("4/8", stream.getvalue())

        reporter.complete("Research workflow completed")
        self.assertEqual(len(bot.messages), 3)
        self.assertFalse(reporter.active)
        self.assertIn("Phase: Completed", bot.messages[-1])

    def test_jsonl_counter_is_durable_and_idempotent(self):
        outcome = SimulationOutcome(
            candidate_id="candidate-1",
            expression_hash="hash",
            fastexpr="rank(close)",
            alpha_id="alpha-1",
            success=True,
        )
        failed = SimulationOutcome(
            candidate_id="candidate-2",
            expression_hash="other-hash",
            fastexpr="-rank(close)",
            success=False,
        )

        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "events.jsonl"
            repository = JsonlRepository(path)
            repository.save_simulation("run-1", outcome)
            repository.save_simulation("run-1", outcome)
            repository.save_simulation(
                "run-2",
                outcome.model_copy(update={"candidate_id": "candidate-3"}),
            )
            repository.save_simulation("run-2", failed)
            counters = JsonlRepository(path).get_generation_counters()
            archives = list((Path(directory) / "raw").rglob("*.json.gz"))
            archive_record = next(
                record
                for record in repository._records()
                if record["event"] == "simulation.saved"
            )
            archived_payload = repository.raw_archiver.restore(
                RawArchiveReference(**{
                    key: value
                    for key, value in archive_record["payload"]["archive"].items()
                    if key != "compression"
                })
            )

            checkpoint = NotificationCheckpoint(
                channel="telegram:research-progress",
                last_notified_simulations=2,
                last_notified_alphas=1,
                notified_at=datetime(2026, 7, 23, tzinfo=timezone.utc),
            )
            repository.save_notification_checkpoint(checkpoint)
            reloaded = JsonlRepository(path).get_notification_checkpoint(
                checkpoint.channel
            )

        self.assertEqual(counters.total_simulations, 3)
        self.assertEqual(counters.generated_alphas, 1)
        self.assertEqual(counters.research_runs, 2)
        self.assertEqual(reloaded.last_notified_simulations, 2)
        self.assertTrue(archives)
        self.assertEqual(archived_payload.alpha_id, "alpha-1")

    def test_first_progress_sends_and_threshold_controls_next_message(self):
        now = datetime(2026, 7, 23, 10, tzinfo=timezone.utc)
        repository = _MemoryRepository(
            GenerationCounters(
                total_simulations=1,
                generated_alphas=1,
                research_runs=1,
                last_generated_at=now,
            )
        )
        bot = _Bot()
        notifier = ResearchProgressNotifier(
            repository,
            policy=ProgressNotificationPolicy(
                enabled=True,
                every_simulations=3,
                min_interval_seconds=3600,
            ),
            bot_factory=lambda: bot,
            clock=lambda: now,
        )

        self.assertTrue(notifier.maybe_notify())
        self.assertFalse(notifier.maybe_notify())
        repository.counters = repository.counters.model_copy(
            update={"total_simulations": 4, "generated_alphas": 3}
        )
        self.assertTrue(notifier.maybe_notify())

        self.assertEqual(len(bot.messages), 2)
        self.assertIn("Simulations generated: 4 (+3)", bot.messages[-1])
        self.assertEqual(repository.checkpoint.telegram_message_id, 77)

    def test_elapsed_interval_sends_when_new_work_exists(self):
        now = datetime(2026, 7, 23, 12, tzinfo=timezone.utc)
        repository = _MemoryRepository(
            GenerationCounters(
                total_simulations=6,
                generated_alphas=4,
                research_runs=2,
            )
        )
        repository.checkpoint = NotificationCheckpoint(
            channel="telegram:research-progress",
            last_notified_simulations=5,
            last_notified_alphas=4,
            notified_at=now - timedelta(hours=2),
        )
        bot = _Bot()
        notifier = ResearchProgressNotifier(
            repository,
            policy=ProgressNotificationPolicy(
                enabled=True,
                every_simulations=10,
                min_interval_seconds=3600,
            ),
            bot_factory=lambda: bot,
            clock=lambda: now,
        )

        self.assertTrue(notifier.maybe_notify())

    def test_failed_delivery_does_not_advance_checkpoint(self):
        now = datetime(2026, 7, 23, 12, tzinfo=timezone.utc)
        repository = _MemoryRepository(
            GenerationCounters(total_simulations=1, generated_alphas=1)
        )
        notifier = ResearchProgressNotifier(
            repository,
            policy=ProgressNotificationPolicy(enabled=True),
            bot_factory=lambda: _Bot(fail=True),
            clock=lambda: now,
        )

        self.assertFalse(notifier.maybe_notify())
        self.assertIsNone(repository.checkpoint)
        self.assertEqual(repository.saved_checkpoints, [])


if __name__ == "__main__":
    unittest.main()
