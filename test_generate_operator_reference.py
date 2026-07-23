import unittest
from datetime import datetime, timezone

import pandas as pd

from generate_operator_reference import render_operator_reference


class RenderOperatorReferenceTests(unittest.TestCase):
    def test_groups_repeated_operator_scopes(self):
        operators = pd.DataFrame(
            [
                {
                    "name": "add",
                    "category": "Arithmetic",
                    "scope": "REGULAR",
                    "definition": "add(x, y)",
                    "description": "Adds inputs element wise.",
                    "documentation": None,
                    "level": "ALL",
                },
                {
                    "name": "add",
                    "category": "Arithmetic",
                    "scope": "COMBO",
                    "definition": "add(x, y)",
                    "description": "Adds inputs element wise.",
                    "documentation": None,
                    "level": "ALL",
                },
            ]
        )

        rendered = render_operator_reference(
            operators,
            generated_at=datetime(2026, 1, 1, tzinfo=timezone.utc),
        )

        self.assertEqual(rendered.count("### `add`"), 1)
        self.assertIn("**Scopes:** `COMBO`, `REGULAR`", rendered)
        self.assertIn("add(x, y)", rendered)
        self.assertIn("Adds inputs element wise.", rendered)

    def test_rejects_incomplete_api_response(self):
        with self.assertRaisesRegex(ValueError, "missing columns"):
            render_operator_reference(pd.DataFrame([{"name": "add"}]))


if __name__ == "__main__":
    unittest.main()
