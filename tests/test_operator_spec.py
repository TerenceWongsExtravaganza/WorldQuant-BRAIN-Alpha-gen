import unittest

from alpha_orchestrator.catalog import CatalogService
from alpha_orchestrator.fastexpr import ExpressionValidationError, FastExprCompiler
from alpha_orchestrator.models import OperatorRecord
from alpha_orchestrator.operator_spec import operator_spec, render_operator_table
from alpha_orchestrator.volume import parse_expression
from tests.test_campaign_feedback import candidate


class OperatorSpecTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalog = CatalogService()
        cls.compiler = FastExprCompiler(
            operators=cls.catalog.operators, fields=cls.catalog.fields
        )
        cls.x = "vec_avg(nws18_qep)"

    def compile(self, text):
        node = parse_expression(text.replace("X", self.x), self.compiler)
        return self.compiler.compile(candidate(node)).fastexpr

    def assertRoundTrips(self, text):
        self.assertEqual(self.compile(text), text.replace("X", self.x))

    def test_every_operator_has_a_spec_and_compiles(self):
        sample = {
            "data": self.x,
            "vector": "nws18_qep",
            "group": "industry",
            "window": "20",
            "number": "1",
        }
        for operator in self.catalog.operators:
            spec = operator_spec(operator)
            self.assertIsNotNone(spec, operator.name)
            call = ", ".join(
                (f"{p.name}=" if p.keyword else "") + sample[p.kind]
                for p in spec.parameters
                if p.required
            )
            with self.subTest(operator.name):
                self.assertRoundTrips(f"{operator.name}({call})")

    def test_valid_forms(self):
        for text in (
            "add(X, X, X)",
            "add(X, X, filter=true)",
            "multiply(X, X, X, filter=true)",
            "subtract(1, X)",
            "max(X, 0)",
            "quantile(X, driver=cauchy, sigma=2)",
            'ts_quantile(X, 20, driver="uniform")',
            'group_rank(X, bucket(rank(X), range="0, 1, 0.1"))',
            "group_rank(X, densify(industry))",
            "group_neutralize(X, group_cartesian_product(sector, industry))",
            "group_mean(X, 1, industry)",
            "trade_when(greater(X, 0), rank(X), -1)",
            "ts_backfill(X, lookback=60)",
        ):
            with self.subTest(text):
                self.assertRoundTrips(text)

    def test_skipped_options_are_filled_with_their_defaults(self):
        self.assertEqual(
            self.compile("normalize(X, limit=2)"),
            f"normalize({self.x}, useStd=false, limit=2)",
        )

    def test_wrong_kinds_are_rejected_with_the_signature(self):
        for text in (
            "group_rank(X, 20)",
            "group_rank(industry, X)",
            "group_rank(X, rank(X))",
            "ts_mean(X, 2.5)",
            "ts_mean(X, 0)",
            "ts_mean(X, industry)",
            "ts_mean(20, X)",
            "rank(industry)",
            "ts_corr(X, 20, X)",
            "quantile(X, driver=normal)",
            "ts_decay_linear(X, 5, dense=3)",
            "winsorize(X, std=rank(X))",
            "ts_backfill(X)",
            "greater(X)",
            "max(X)",
            "vec_avg(X)",
            "ts_mean(nws18_qep, 20)",
        ):
            with self.subTest(text), self.assertRaises(ExpressionValidationError):
                self.compile(text)
        with self.assertRaises(ExpressionValidationError) as caught:
            self.compile("group_rank(X, 20)")
        self.assertIn("group_rank(x: data, group: group)", str(caught.exception))

    def test_unreadable_signature_is_not_enforced(self):
        record = OperatorRecord(
            name="mystery",
            category="Special",
            scopes=["REGULAR"],
            definitions=["see documentation"],
            description="",
        )
        self.assertIsNone(operator_spec(record))

    def test_table_lists_every_operator(self):
        table = render_operator_table(self.catalog.operators)
        for operator in self.catalog.operators:
            self.assertIn(f"`{operator.name}(", table)


if __name__ == "__main__":
    unittest.main()
