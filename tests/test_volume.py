import json
import sys
import tempfile
import types
import unittest
from pathlib import Path
from unittest.mock import patch

import pandas as pd

from alpha_orchestrator.catalog import CatalogService
from alpha_orchestrator.fastexpr import ExpressionValidationError, FastExprCompiler
from alpha_orchestrator.models import BrainConfig, SimulationPolicy
from alpha_orchestrator.volume import (
    VolumeRunner,
    VolumeSettings,
    expand_templates,
    invert,
    parse_expression,
    select_fields,
)


class _Catalog:
    catalog = None

    @classmethod
    def get(cls):
        if cls.catalog is None:
            cls.catalog = CatalogService()
        return cls.catalog


def _compiler():
    catalog = _Catalog.get()
    return FastExprCompiler(operators=catalog.operators, fields=catalog.fields)


class ParseTests(unittest.TestCase):
    def test_parses_nested_calls_keywords_and_groups(self):
        compiler = _compiler()
        field = select_fields(_Catalog.get().fields, BrainConfig(), max_fields=1)[0].id
        node = parse_expression(
            f"group_rank(winsorize(ts_mean({field}, 20), std=4), industry)", compiler
        )
        self.assertEqual(node.operator, "group_rank")
        self.assertEqual(node.arguments[0].arguments[1].literal, 4)
        self.assertEqual(node.arguments[1].literal, "industry")

    def test_rejects_unknown_option_and_garbage(self):
        compiler = _compiler()
        with self.assertRaises(ExpressionValidationError):
            parse_expression("winsorize(close, nope=4)", compiler)
        with self.assertRaises(ExpressionValidationError):
            parse_expression("rank(close))", compiler)

    def test_pair_templates_use_partners_from_the_same_dataset(self):
        from alpha_orchestrator.models import FieldRecord

        def make(field_id, dataset):
            return FieldRecord(
                id=field_id, type="MATRIX", dataset_id=dataset, dataset_name=dataset,
                category="c", instrument_type="EQUITY", region="USA",
                universe="TOP3000", delay=1,
            )

        fields = [make("a1", "a"), make("a2", "a"), make("b1", "b")]
        out = expand_templates(["subtract({x}, {y})"], fields)
        self.assertEqual(len(out), 1)  # the swap only flips the sign
        self.assertEqual(
            sorted(expand_templates(["divide({x}, {y})"], fields)),
            ["divide(a1, a2)", "divide(a2, a1)"],
        )
        self.assertEqual(
            len(expand_templates(["subtract({x}, {y})"], fields, sign_mirrors=False)), 2
        )

    def test_swapped_pairs_are_dropped_only_when_equivalent(self):
        from alpha_orchestrator.volume import _swap_is_redundant

        for template in (
            "group_rank(ts_corr(rank({x}), rank({y}), {d}), {g})",
            "group_neutralize(multiply(ts_rank({x}, {d}), ts_rank({y}, {d})), {g})",
            "group_rank(ts_mean(subtract(rank({x}), rank({y})), {d}), {g})",
        ):
            self.assertTrue(_swap_is_redundant(template), template)
        for template in (
            "group_neutralize(ts_regression({x}, {y}, {d}), {g})",
            "rank(ts_zscore(divide({x}, {y}), {d}))",
            "rank(abs(subtract({x}, {y})))",
            "rank(subtract(ts_mean({x}, 5), {y}))",
            "trade_when(greater({y}, 0), rank({x}), -1)",
        ):
            self.assertFalse(_swap_is_redundant(template), template)

    def test_less_crowded_datasets_come_first(self):
        from alpha_orchestrator.models import FieldRecord

        def make(field_id, dataset):
            return FieldRecord(
                id=field_id, type="MATRIX", dataset_id=dataset, dataset_name=dataset,
                category="c", instrument_type="EQUITY", region="USA",
                universe="TOP3000", delay=1,
            )

        fields = [make("busy1", "busy"), make("quiet1", "quiet")]
        chosen = select_fields(
            fields, BrainConfig(), max_fields=1, dataset_users={"busy": 9000, "quiet": 3}
        )
        self.assertEqual([item.id for item in chosen], ["quiet1"])
        capped = select_fields(
            fields, BrainConfig(), dataset_users={"busy": 9000, "quiet": 3},
            max_dataset_users=100,
        )
        self.assertEqual([item.id for item in capped], ["quiet1"])

    def test_underutilized_only_needs_an_explicit_tag(self):
        from alpha_orchestrator.models import FieldRecord

        def make(field_id, tag):
            return FieldRecord(
                id=field_id, type="MATRIX", dataset_id="d", dataset_name="d",
                category="c", instrument_type="EQUITY", region="USA",
                universe="TOP3000", delay=1, underutilized=tag,
            )

        fields = [make("yes1", True), make("no1", False), make("unknown1", None)]
        chosen = select_fields(fields, BrainConfig(), underutilized_only=True)
        self.assertEqual([item.id for item in chosen], ["yes1"])

    def test_underutilized_tag_survives_the_field_cache(self):
        from alpha_orchestrator.catalog import parse_field_catalog
        from dataset_fields import render_dataset_fields_markdown

        frame = pd.DataFrame(
            [
                {"id": "a", "type": "MATRIX", "underutilized": True},
                {"id": "b", "type": "MATRIX", "underutilized": False},
                {"id": "c", "type": "MATRIX"},
            ]
        )
        text = render_dataset_fields_markdown(
            frame, pd.Series({"id": "d", "name": "D"}), instrument_type="EQUITY",
            region="USA", universe="TOP3000", delay=1,
        )
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "d.md"
            path.write_text(text, encoding="utf-8")
            _, fields = parse_field_catalog(path)
        self.assertEqual(
            {item.id: item.underutilized for item in fields},
            {"a": True, "b": False, "c": None},
        )

    def test_identifier_fields_are_skipped(self):
        from alpha_orchestrator.models import FieldRecord

        def make(field_id, description=""):
            return FieldRecord(
                id=field_id, description=description, type="MATRIX",
                dataset_id="d", dataset_name="d", category="c",
                instrument_type="EQUITY", region="USA", universe="TOP3000", delay=1,
            )

        chosen = select_fields(
            [make("ern6_company_name"), make("ern6_actual_url"), make("forward_pe")],
            BrainConfig(),
        )
        self.assertEqual([item.id for item in chosen], ["forward_pe"])

    def test_invert_unwraps_a_leading_reverse(self):
        self.assertEqual(invert("reverse(rank(x))"), "rank(x)")
        self.assertEqual(invert("rank(x)"), "reverse(rank(x))")

    def test_expansion_fills_every_slot_once(self):
        fields = select_fields(_Catalog.get().fields, BrainConfig(), max_fields=3)
        out = expand_templates(
            ["rank(ts_mean({x}, {d}))", "group_rank({x}, {g})"],
            fields,
            windows=[20, 60],
            groups=["industry"],
        )
        self.assertEqual(len(out), 3 * 2 + 3)
        self.assertFalse(any("{" in text for text in out))


def _fake_ace(sharpe_for):
    fake = types.ModuleType("ace_lib")
    fake.DEFAULT_CONFIG = {}
    calls = {"multi": 0, "corr": 0}

    def generate_alpha(regular, **kwargs):
        return {
            "type": "REGULAR",
            "regular": regular,
            "settings": {
                "region": kwargs.get("region"),
                "universe": kwargs.get("universe"),
                "delay": kwargs.get("delay"),
                "decay": kwargs.get("decay"),
                "neutralization": kwargs.get("neutralization"),
                "truncation": kwargs.get("truncation"),
                "pasteurization": kwargs.get("pasteurization"),
                "nanHandling": kwargs.get("nan_handling"),
                "maxTrade": kwargs.get("max_trade"),
            },
        }

    def multi(session, payloads, **kwargs):
        calls["multi"] += len(payloads)
        return [
            {
                "alpha_id": f"a{index}",
                "simulate_data": item,
                "is_stats": [
                    {"sharpe": sharpe_for(item["regular"]), "fitness": 1.5, "turnover": 0.2}
                ],
                "is_tests": [{"name": "LOW_SHARPE", "result": "PASS"}],
            }
            for index, item in enumerate(payloads)
        ]

    def corr(name):
        def check(session, alpha_id, threshold=0.7, timeout=None):
            calls["corr"] += 1
            return pd.DataFrame([{"name": name, "result": "PASS", "value": 0.1}])

        return check

    fake.generate_alpha = generate_alpha
    fake.get_daily_pnl = lambda session, alpha_id, timeout=None: pd.Series([1.0] * 500)
    fake.simulate_alpha_list_multi = multi
    fake.simulate_alpha_list = multi
    fake.check_self_corr_test = corr("SELF_CORRELATION")
    fake.check_prod_corr_test = corr("PROD_CORRELATION")
    return fake, calls


class VolumeRunnerTests(unittest.TestCase):
    def _runner(self, tmp, limit, templates):
        catalog = _Catalog.get()
        return VolumeRunner(
            session=object(),
            compiler=_compiler(),
            fields=catalog.fields,
            settings=VolumeSettings(
                config=BrainConfig(),
                templates=templates,
                windows=[20],
                max_simulations=limit,
                max_fields=20,
            ),
            output_dir=Path(tmp),
            policy=SimulationPolicy(max_concurrent_simulations=1),
            log=lambda message: None,
        )

    def test_runs_to_budget_flips_negatives_and_resumes(self):
        def sharpe(expression):
            if expression.startswith("reverse("):
                return 1.6
            return -1.6 if "ts_mean" in expression else 0.2

        fake, calls = _fake_ace(sharpe)
        templates = ["rank(ts_mean({x}, {d}))", "rank(ts_zscore({x}, {d}))"]
        with tempfile.TemporaryDirectory() as tmp, patch.dict(
            sys.modules, {"ace_lib": fake}
        ):
            summary = self._runner(tmp, 30, templates).run()
            self.assertEqual(summary["simulations_used"], 30)
            self.assertEqual(calls["multi"], 30)
            rows = [
                json.loads(line)
                for line in (Path(tmp) / "results.jsonl").read_text().splitlines()
            ]
            self.assertTrue(any(row["flipped_from"] for row in rows))
            passing = (Path(tmp) / "passing.jsonl").read_text().splitlines()
            self.assertTrue(passing)
            # Correlation only for the passing (flipped) alphas.
            self.assertEqual(calls["corr"], 2 * len(passing))

            # A second run with a higher cap resumes and simulates only new ones.
            again = self._runner(tmp, 35, templates).run()
            self.assertEqual(again["simulations_used"], 35)
            self.assertEqual(calls["multi"], 35)
            keys = [
                json.loads(line)["plan_key"]
                for line in (Path(tmp) / "results.jsonl").read_text().splitlines()
            ]
            self.assertEqual(len(keys), len(set(keys)))

    def test_other_datasets_fill_the_z_slot(self):
        fields = _Catalog.get().fields
        datasets = sorted({item.dataset_id for item in fields if item.region == "USA"})
        first, second = datasets[:2]
        with tempfile.TemporaryDirectory() as tmp:
            runner = VolumeRunner(
                session=object(),
                compiler=_compiler(),
                fields=fields,
                settings=VolumeSettings(
                    config=BrainConfig(),
                    templates=["add(rank({x}), rank({z}))"],
                    dataset_ids=[first],
                    partner_dataset_ids=[second],
                    min_coverage=0.0,
                ),
                output_dir=Path(tmp),
                policy=SimulationPolicy(),
                log=lambda message: None,
            )
            texts = runner.expressions()
        by_id = {item.id: item.dataset_id for item in fields if item.region == "USA"}
        self.assertTrue(texts)
        for text in texts:
            x, z = text[len("add(rank("):-2].split("), rank(")
            self.assertEqual((by_id[x], by_id[z]), (first, second))
        with self.assertRaises(ValueError):
            expand_templates(["rank({z})"], fields[:1])

    def test_a_new_run_skips_what_earlier_runs_simulated(self):
        fake, _ = _fake_ace(lambda expression: 0.2)
        with tempfile.TemporaryDirectory() as tmp, patch.dict(
            sys.modules, {"ace_lib": fake}
        ):
            def keys(name):
                path = Path(tmp) / name / "results.jsonl"
                return {
                    json.loads(line)["plan_key"]
                    for line in path.read_text().splitlines()
                }

            self._runner(Path(tmp) / "a", 10, ["rank({x})"]).run()
            self._runner(Path(tmp) / "b", 5, ["rank({x})"]).run()
            self.assertEqual(len(keys("b")), 5)
            self.assertFalse(keys("a") & keys("b"))

    def test_followups_flip_negatives_vary_near_misses_and_skip_artifacts(self):
        with tempfile.TemporaryDirectory() as tmp:
            runner = self._runner(tmp, 10, ["rank({x})"])
            base = BrainConfig()
            flip = runner.followups(
                "rank(ts_mean(x, 20))", base,
                {"sharpe": -1.5, "fitness": 0.1, "turnover": 0.05}, 0,
            )
            self.assertEqual([text for text, _ in flip], ["reverse(rank(ts_mean(x, 20)))"])
            near = runner.followups(
                "rank(ts_mean(x, 20))", base,
                {"sharpe": 1.4, "fitness": 0.7, "turnover": 0.5}, 0,
            )
            self.assertEqual(
                [(text, variant.neutralization) for text, variant in near],
                [
                    ("rank(ts_mean(x, 20))", "SUBINDUSTRY"),
                    ("rank(ts_mean(x, 20))", "CROWDING"),
                    ("rank(ts_mean(x, 60))", "INDUSTRY"),
                    ("ts_decay_linear(rank(ts_mean(x, 20)), 5)", "INDUSTRY"),
                ],
            )
            blocked = runner.followups(
                "rank(ts_corr(x, y, 120))", base,
                {"sharpe": 1.9, "fitness": 1.1, "turnover": 0.05,
                 "failed_checks": ["LOW_SUB_UNIVERSE_SHARPE"]}, 0,
            )
            self.assertEqual(
                [(text, variant.neutralization) for text, variant in blocked],
                [
                    ("rank(ts_corr(x, y, 120))", "SUBINDUSTRY"),
                    ("rank(ts_corr(x, y, 120))", "CROWDING"),
                    ("rank(ts_corr(x, y, 250))", "INDUSTRY"),
                ],
            )
            self.assertEqual(
                runner.followups("r(x)", base, {"sharpe": 1.4, "fitness": 0.7}, 2), []
            )
            self.assertEqual(runner.followups("r(x)", base, {"sharpe": -45.0}, 0), [])
            self.assertEqual(
                runner.followups(
                    "r(x)", base,
                    {"sharpe": -2.0, "failed_checks": ["CONCENTRATED_WEIGHT"]}, 0,
                ),
                [],
            )

    def test_crowding_retest_is_optional_and_limited_to_its_regions(self):
        row = {"sharpe": 1.4, "fitness": 0.7, "turnover": 0.05}

        def used(runner, config):
            return {
                variant.neutralization
                for _, variant in runner.followups("rank(x)", config, row, 0)
            }

        with tempfile.TemporaryDirectory() as tmp:
            runner = self._runner(tmp, 10, ["rank({x})"])
            self.assertIn("CROWDING", used(runner, BrainConfig()))
            self.assertNotIn(
                "CROWDING", used(runner, BrainConfig(region="CHN", universe="TOP2000U"))
            )
            runner.settings.crowding_retest = False
            self.assertNotIn("CROWDING", used(runner, BrainConfig()))

    def test_power_pool_file_is_separate_from_passing(self):
        fitness_fails = {
            "alpha_id": "pool", "fastexpr": "rank(ts_mean(x, 20))", "sharpe": 1.1,
            "fitness": 0.6, "turnover": 0.2, "failed_checks": ["LOW_FITNESS"],
        }
        artefact = {**fitness_fails, "alpha_id": "artefact"}
        with tempfile.TemporaryDirectory() as tmp:
            runner = self._runner(tmp, 10, ["rank({x})"])
            runner.results_path.write_text(
                "".join(json.dumps(row) + "\n" for row in (fitness_fails, artefact))
            )
            runner.correlations_path.write_text(
                json.dumps({**artefact, "pnl_check": {"result": "FAIL"}}) + "\n"
            )
            summary = runner.summary(used=2, compile_errors=0, stats={})
            self.assertEqual(summary["power_pool_candidates"], 1)
            self.assertEqual(summary["passing"], 0)
            saved = json.loads(runner.power_pool_path.read_text())
            self.assertEqual(saved["alpha_id"], "pool")
            self.assertIn("POWER_POOL_CORRELATION", saved["power_pool"]["to_check"])

    def test_timed_out_correlation_is_rechecked_once(self):
        fake, calls = _fake_ace(lambda expression: 1.0)
        row = {
            "alpha_id": "abc", "plan_key": "rank(x)|INDUSTRY|0",
            "passed_gates": False, "failed_checks": [],
            "sharpe": 1.6, "fitness": 1.1, "turnover": 0.15,
            "correlation": {"PROD_CORRELATION": {"result": "PENDING", "value": None}},
        }
        with tempfile.TemporaryDirectory() as tmp, patch.dict(
            sys.modules, {"ace_lib": fake}
        ):
            runner = self._runner(tmp, 10, ["rank({x})"])
            runner.output_dir.mkdir(parents=True, exist_ok=True)
            runner.results_path.write_text(json.dumps(row) + "\n")
            self.assertEqual(
                runner.recheck_pending_correlations(),
                {"checked": 1, "passed": 1, "artefacts": 0, "still_queued": 0},
            )
            self.assertEqual(
                runner.recheck_pending_correlations(),
                {"checked": 0, "passed": 0, "artefacts": 0, "still_queued": 0},
            )
            self.assertIn("abc", runner.passing_path.read_text())

    def test_next_wave_starts_while_previous_results_are_read(self):
        import threading
        import time as clock

        fake, calls = _fake_ace(lambda expression: 0.2)
        inner = fake.simulate_alpha_list_multi
        active = {"now": 0, "max": 0}
        lock = threading.Lock()

        def multi(session, payloads, **kwargs):
            results = inner(session, payloads)
            kwargs["progress_callback"]("statistics", 0, len(payloads))
            with lock:
                active["now"] += 1
                active["max"] = max(active["max"], active["now"])
            clock.sleep(1.0)  # reading results
            with lock:
                active["now"] -= 1
            return results

        fake.simulate_alpha_list_multi = multi
        with tempfile.TemporaryDirectory() as tmp, patch.dict(
            sys.modules, {"ace_lib": fake}
        ):
            summary = self._runner(tmp, 40, ["rank(ts_mean({x}, {d}))", "rank({x})"]).run()
        self.assertEqual(summary["simulations_used"], 40)
        self.assertEqual(active["max"], 2)

    def test_next_wave_starts_when_one_slot_comes_free(self):
        import threading

        fake, calls = _fake_ace(lambda expression: 0.2)
        inner = fake.simulate_alpha_list_multi
        second_started = threading.Event()
        waves = []
        overlapped = []

        def multi(session, payloads, **kwargs):
            waves.append(len(payloads))
            if len(waves) == 1:
                # One batch of this wave is still simulating, one slot is free.
                kwargs["progress_callback"]("simulation", len(payloads) - 1, len(payloads))
                overlapped.append(second_started.wait(10))
            else:
                second_started.set()
            return inner(session, payloads)

        fake.simulate_alpha_list_multi = multi
        with tempfile.TemporaryDirectory() as tmp, patch.dict(
            sys.modules, {"ace_lib": fake}
        ):
            runner = self._runner(tmp, 40, ["rank(ts_mean({x}, {d}))", "rank({x})"])
            runner.base_policy = SimulationPolicy(max_concurrent_simulations=2)
            runner.settings.batches_per_wave = 1
            summary = runner.run()
        self.assertEqual(waves[0], 20)
        self.assertEqual(overlapped, [True])
        self.assertEqual(summary["simulations_used"], 40)

    def test_overlapping_calls_share_the_slot_limit(self):
        import threading
        import time as clock

        import ace_lib

        lock = threading.Lock()
        active = {"now": 0, "max": 0}

        def progress(session, response):
            with lock:
                active["now"] += 1
                active["max"] = max(active["max"], active["now"])
            clock.sleep(0.05)
            with lock:
                active["now"] -= 1
            return {"completed": False, "result": {}}

        session = types.SimpleNamespace(_simulation_gate=threading.BoundedSemaphore(2))
        with patch.object(
            ace_lib, "check_session_and_relogin", lambda s: s
        ), patch.object(ace_lib, "start_simulation", lambda s, data: None), patch.object(
            ace_lib, "multisimulation_progress", progress
        ), patch.object(ace_lib, "simulation_progress", progress):
            threads = [
                threading.Thread(target=ace_lib.simulate_multi_alpha, args=(session, [{}] * n))
                for n in (1, 2, 2, 1, 2, 1)
            ]
            for thread in threads:
                thread.start()
            for thread in threads:
                thread.join()
        self.assertEqual(active["max"], 2)

    def test_a_busy_slot_is_retried(self):
        import ace_lib

        busy = types.SimpleNamespace(
            status_code=429, text='{"detail": "CONCURRENT_SIMULATION_LIMIT_EXCEEDED"}'
        )
        sent = types.SimpleNamespace(status_code=201, text="")
        other = types.SimpleNamespace(status_code=400, text="bad expression")
        with patch.object(ace_lib.time, "sleep") as sleep:
            for answers, expected, waits in (
                ([busy, busy, sent], sent, 2),
                ([other], other, 0),
            ):
                sleep.reset_mock()
                queue = iter(answers)
                session = types.SimpleNamespace(post=lambda url, json: next(queue))
                self.assertIs(ace_lib.start_simulation(session, {}), expected)
                self.assertEqual(sleep.call_count, waits)

    def test_artefacts_are_rejected_before_correlation(self):
        fake, calls = _fake_ace(lambda expression: 1.0)
        # Flat for years, then a few huge days.
        fake.get_daily_pnl = lambda session, alpha_id, timeout=None: pd.Series(
            [0.0] * 2000 + [100.0] * 10 + [1.0] * 70
        )
        row = {
            "alpha_id": "abc", "passed_gates": False, "failed_checks": [],
            "sharpe": 2.4, "fitness": 5.4, "turnover": 0.055,
        }
        with tempfile.TemporaryDirectory() as tmp, patch.dict(
            sys.modules, {"ace_lib": fake}
        ):
            runner = self._runner(tmp, 10, ["rank({x})"])
            runner.output_dir.mkdir(parents=True, exist_ok=True)
            runner.results_path.write_text(json.dumps(row) + "\n")
            self.assertEqual(runner.recheck_pending_correlations()["artefacts"], 1)
            self.assertEqual(calls["corr"], 0)
            self.assertFalse(runner.passing_path.exists())
            self.assertEqual(runner.recheck_pending_correlations()["artefacts"], 0)
            self.assertFalse(runner.correlation_pending({**row, "holdings": 0.0}))

    def test_short_history_is_allowed_but_rare_trading_is_not(self):
        from alpha_orchestrator.models import EvaluationThresholds
        from alpha_orchestrator.volume import pnl_concentration

        limits = EvaluationThresholds()
        new_dataset = [0.0] * 1900 + [1.0] * 600
        self.assertEqual(pnl_concentration(new_dataset, limits)["result"], "PASS")
        # 83 active days of 360 since the first trade.
        rare = [0.0] * 2140 + ([1.0] + [0.0] * 3) * 83 + [0.0] * 28
        self.assertEqual(pnl_concentration(rare, limits)["result"], "FAIL")
        too_short = [0.0] * 2400 + [1.0] * 100
        self.assertEqual(pnl_concentration(too_short, limits)["result"], "FAIL")

    def test_a_simulation_that_never_finishes_is_given_up(self):
        import itertools

        import ace_lib

        class Response:
            status_code = 201
            headers = {"Location": "url", "Retry-After": "5"}
            text = ""

        session = type("S", (), {"get": lambda self, url: Response()})()
        for poll in (ace_lib.multisimulation_progress, ace_lib.simulation_progress):
            clock = itertools.count(0, 400)
            with patch.object(ace_lib.time, "sleep"), patch.object(
                ace_lib.time, "monotonic", lambda: next(clock)
            ):
                self.assertFalse(poll(session, Response())["completed"])

    def test_stop_file_sends_nothing_new(self):
        fake, calls = _fake_ace(lambda expression: 0.2)
        with tempfile.TemporaryDirectory() as tmp, patch.dict(
            sys.modules, {"ace_lib": fake}
        ):
            (Path(tmp) / "STOP").touch()
            summary = self._runner(tmp, 40, ["rank({x})"]).run()
        self.assertEqual(calls["multi"], 0)
        self.assertEqual(summary["this_run"]["stopped"], "STOP file")

    def test_correlation_checks_can_wait_for_a_later_recheck(self):
        fake, calls = _fake_ace(lambda expression: 1.6)
        with tempfile.TemporaryDirectory() as tmp, patch.dict(
            sys.modules, {"ace_lib": fake}
        ):
            runner = self._runner(tmp, 10, ["rank({x})"])
            summary = runner.run(correlation_worker=False)
            self.assertEqual(calls["corr"], 0)
            self.assertEqual(calls["multi"], 10)
            self.assertGreater(summary["this_run"]["awaiting_correlation"], 0)
            self.assertFalse(runner.passing_path.exists())
            runner.recheck_pending_correlations()
            self.assertGreater(calls["corr"], 0)
            self.assertTrue(runner.passing_path.read_text())

    def test_missing_pnl_never_passes(self):
        fake, calls = _fake_ace(lambda expression: 1.0)

        def broken(session, alpha_id, timeout=None):
            raise RuntimeError("no answer")

        fake.get_daily_pnl = broken
        row = {
            "alpha_id": "abc", "passed_gates": False, "failed_checks": [],
            "sharpe": 1.6, "fitness": 1.1, "turnover": 0.15,
        }
        with tempfile.TemporaryDirectory() as tmp, patch.dict(
            sys.modules, {"ace_lib": fake}
        ):
            runner = self._runner(tmp, 10, ["rank({x})"])
            runner.output_dir.mkdir(parents=True, exist_ok=True)
            runner.results_path.write_text(json.dumps(row) + "\n")
            self.assertEqual(runner.recheck_pending_correlations()["still_queued"], 1)
            self.assertFalse(runner.passing_path.exists())

    def test_code_and_date_fields_are_not_signals(self):
        from alpha_orchestrator.volume import NON_SIGNAL_FIELD

        for text in (
            "eps_original_currency_fast_d1 Currency code for the original currency",
            "currency_type_eps_annual12 Integer code for the report currency",
            "estimate_currency_code_9 Integer currency code, decode via currency table",
            "forecast_actual_flag_3 0 backfilled, 1 forecast, 2 actual",
            "anl83_ceoattendence CEO attended the call (1=yes, 0=no)",
            "reporting_period_end_date_utc The UTC date marking the end",
            "forecast_actual_flag_ebit_annual12 Provenance/status flag",
        ):
            self.assertTrue(NON_SIGNAL_FIELD.search(text), text)
        for text in (
            "bullish_flag_similarity_median_h60 Median similarity to the flag pattern",
            "total_equity_market_value_usd Market value on the computation date",
            "forward_pe Forward PE as of the report date",
        ):
            self.assertFalse(NON_SIGNAL_FIELD.search(text), text)

    def test_unanswered_correlation_stays_queued(self):
        fake, calls = _fake_ace(lambda expression: 1.0)

        def no_answer(session, alpha_id, threshold=0.7, timeout=None):
            return pd.DataFrame([{"name": "X", "result": "PENDING", "value": None}])

        fake.check_prod_corr_test = no_answer
        row = {
            "alpha_id": "abc", "plan_key": "rank(x)|INDUSTRY|0",
            "passed_gates": False, "failed_checks": [],
            "sharpe": 1.6, "fitness": 1.1, "turnover": 0.15,
        }
        with tempfile.TemporaryDirectory() as tmp, patch.dict(
            sys.modules, {"ace_lib": fake}
        ):
            runner = self._runner(tmp, 10, ["rank({x})"])
            runner.output_dir.mkdir(parents=True, exist_ok=True)
            runner.results_path.write_text(json.dumps(row) + "\n")
            self.assertEqual(runner.recheck_pending_correlations()["still_queued"], 1)
            self.assertEqual(runner.recheck_pending_correlations()["still_queued"], 1)
            self.assertFalse(runner.passing_path.exists())

    def test_recheck_skips_alphas_below_the_bar(self):
        with tempfile.TemporaryDirectory() as tmp:
            runner = self._runner(tmp, 10, ["rank({x})"])
            weak = {
                "alpha_id": "w", "passed_gates": False, "failed_checks": [],
                "sharpe": 0.8, "fitness": 0.5, "turnover": 0.2,
                "correlation": {"PROD_CORRELATION": {"result": "PENDING"}},
            }
            self.assertFalse(runner.correlation_pending(weak))

    def test_mostly_empty_wave_stops_without_marking_anything_done(self):
        fake, calls = _fake_ace(lambda expression: 0.5)
        fake.simulate_alpha_list_multi = lambda session, payloads, **kwargs: [
            {"alpha_id": None, "simulate_data": item} for item in payloads
        ]
        fake.simulate_alpha_list = fake.simulate_alpha_list_multi
        with tempfile.TemporaryDirectory() as tmp, patch.dict(
            sys.modules, {"ace_lib": fake}
        ):
            summary = self._runner(tmp, 100, ["rank(ts_mean({x}, {d}))"]).run()
            self.assertIn("stopped", summary["this_run"])
            self.assertFalse((Path(tmp) / "results.jsonl").exists())


class NamedSlotTests(unittest.TestCase):
    def test_grouped_options_stay_together(self):
        from alpha_orchestrator.volume import expand_templates, fill_slots

        slots = {"o": [{"a": "a1", "b": "b1"}, {"a": "a2", "b": "b2"}], "s": ["p", "q"]}
        filled = fill_slots(["add({o.a}, {o.b})", "ts_corr({o.a}, {s}, {d})"], slots)
        self.assertEqual(filled[:2], ["add(a1, b1)", "add(a2, b2)"])
        self.assertEqual(len(filled), 6)
        self.assertEqual(
            len(expand_templates(filled, [], windows=[20, 60], groups=[])), 10
        )
        with self.assertRaises(ValueError):
            fill_slots(["rank({o.c})"], slots)

    def test_idea_files_load_with_their_slots(self):
        from pathlib import Path

        from alpha_orchestrator.volume import fill_slots, load_templates

        root = Path(__file__).resolve().parents[1] / "templates"
        for path in sorted((root / "ideas").glob("*.json")):
            self.assertTrue(fill_slots(*load_templates(path)), path.name)
        self.assertEqual(load_templates(root / "two_field.json")[1], {})


if __name__ == "__main__":
    unittest.main()
