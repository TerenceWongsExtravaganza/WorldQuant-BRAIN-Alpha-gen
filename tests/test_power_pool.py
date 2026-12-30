import unittest

from alpha_orchestrator.power_pool import candidates, expression_usage, screen


def row(**changes):
    return {
        "alpha_id": "a1",
        "fastexpr": "group_rank(ts_mean(x, 20), industry)",
        "sharpe": 1.1,
        "fitness": 0.6,
        "turnover": 0.2,
        "holdings": 1500,
        "failed_checks": [],
        **changes,
    }


class ExpressionUsageTests(unittest.TestCase):
    def test_free_operators_and_support_fields_do_not_count(self):
        self.assertEqual(
            expression_usage("group_rank(ts_backfill(x, lookback=120), industry)"),
            (1, ["x"]),
        )

    def test_repeats_and_symbols_count_as_operators(self):
        self.assertEqual(
            expression_usage("rank(x / y) - rank(x)"), (4, ["x", "y"])
        )

    def test_literals_options_and_variables_are_not_fields(self):
        self.assertEqual(
            expression_usage(
                'g = bucket(rank(cap), range="0.1,1,0.1"); trade_when(x > 1, group_rank(y, g), -1)'
            ),
            (5, ["cap", "x", "y"]),
        )


class ScreenTests(unittest.TestCase):
    def test_regular_gate_failures_become_warnings(self):
        verdict = screen(
            row(failed_checks=["LOW_FITNESS", "PROD_CORRELATION", "LOW_SHARPE"])
        )
        self.assertTrue(verdict["candidate"], verdict["reasons"])
        self.assertEqual(
            verdict["warnings"], ["LOW_FITNESS", "LOW_SHARPE", "PROD_CORRELATION"]
        )
        self.assertIn("POWER_POOL_CORRELATION", verdict["to_check"])

    def test_required_checks_and_unknown_checks_reject(self):
        for name in ("LOW_SUB_UNIVERSE_SHARPE", "HIGH_TURNOVER", "SOME_NEW_CHECK"):
            self.assertFalse(screen(row(failed_checks=[name]))["candidate"], name)

    def test_limits_reject(self):
        for changes in (
            {"sharpe": 0.99},
            {"sharpe": 45.0},
            {"sharpe": None},
            {"turnover": 0.71},
            {"turnover": None},
            {"holdings": 1},
            {"alpha_id": None},
            {"pnl_check": {"result": "FAIL"}},
            {"fastexpr": "add(add(a, b), add(c, d))"},
            {"fastexpr": "rank(" * 9 + "x" + ")" * 9},
        ):
            self.assertFalse(screen(row(**changes))["candidate"], changes)

    def test_limits_are_inclusive(self):
        self.assertTrue(
            screen(row(sharpe=1.0, turnover=0.7, fastexpr="rank(" * 8 + "x" + ")" * 8))[
                "candidate"
            ]
        )

    def test_unknown_field_tag_is_not_reported_as_underutilized(self):
        def tag(tags):
            return screen(row(), underutilized=tags)["all_fields_underutilized"]

        self.assertIs(tag({"x": True}), True)
        self.assertIs(tag({"x": False}), False)
        self.assertIsNone(tag({}))

    def test_candidates_are_sorted_and_unique(self):
        found = candidates(
            [row(), row(alpha_id="a2", sharpe=1.4), row(), row(alpha_id="a3", sharpe=0.2)]
        )
        self.assertEqual([item["alpha_id"] for item in found], ["a2", "a1"])


if __name__ == "__main__":
    unittest.main()
