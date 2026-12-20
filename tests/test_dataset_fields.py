import json
import sys
import tempfile
import types
import unittest
from datetime import datetime, timezone
from pathlib import Path
from unittest.mock import Mock
from unittest.mock import patch

import pandas as pd
import ace_lib as ace

from dataset_fields import (
    find_cached_dataset_fields,
    get_or_fetch_dataset_fields,
    render_dataset_fields_markdown,
)


class DatasetFieldsTests(unittest.TestCase):
    def setUp(self):
        self.dataset = pd.Series(
            {
                "id": "news18",
                "name": "Example News",
                "description": "News sentiment dataset.",
                "category_name": "News",
                "fieldCount": 2,
                "userCount": 120,
                "alphaCount": 340,
                "coverage": 0.85,
                "valueScore": 7,
            }
        )
        self.fields = pd.DataFrame(
            [
                {
                    "id": "news_sentiment",
                    "description": "Daily news sentiment.",
                    "type": "MATRIX",
                    "userCount": 10,
                    "alphaCount": 20,
                    "coverage": 0.75,
                    "valueScore": 6,
                },
                {
                    "id": "news_topics",
                    "description": "Detected topics.",
                    "type": "VECTOR",
                    "userCount": 5,
                    "alphaCount": 8,
                    "coverage": 0.5,
                    "valueScore": 4,
                },
            ]
        )

    def test_render_includes_availability_descriptions_and_metrics(self):
        rendered = render_dataset_fields_markdown(
            self.fields,
            self.dataset,
            instrument_type="EQUITY",
            region="USA",
            universe="TOP3000",
            delay=1,
            generated_at=datetime(2026, 1, 1, tzinfo=timezone.utc),
        )

        self.assertIn("# Example News (`news18`) data fields", rendered)
        self.assertIn("### `news_sentiment`", rendered)
        self.assertIn("Daily news sentiment.", rendered)
        self.assertIn("- Region: `USA`", rendered)
        self.assertIn("- Universe: `TOP3000`", rendered)
        self.assertIn("- Alphas generated: 20", rendered)
        self.assertIn("- Coverage: 0.75 (75.00%)", rendered)
        self.assertIn("VECTOR fields normally require", rendered)

    def test_cache_hit_does_not_import_or_call_ace(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory) / "fields"
            cached = root / "news" / "example-news--news18" / (
                "equity__usa__top3000__delay-1.md"
            )
            cached.parent.mkdir(parents=True)
            cached.write_text(
                '---\ndataset_id: "news18"\n---\n',
                encoding="utf-8",
            )
            (root / ".field-cache-index.json").write_text(
                json.dumps(
                    {
                        "version": 1,
                        "entries": {
                            "news18|EQUITY|USA|TOP3000|1": str(
                                cached.relative_to(root)
                            )
                        },
                    }
                ),
                encoding="utf-8",
            )

            result, fetched = get_or_fetch_dataset_fields(
                "news18",
                fields_root=root,
            )

            self.assertEqual(result, cached)
            self.assertFalse(fetched)

    def test_cache_miss_fetches_and_categorizes(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory) / "fields"
            fake_ace = types.ModuleType("ace_lib")
            fake_ace.start_session = Mock(return_value=object())
            fake_ace.get_datasets = Mock(
                return_value=pd.DataFrame([self.dataset.to_dict()])
            )
            fake_ace.get_datafields = Mock(return_value=self.fields)
            previous = sys.modules.get("ace_lib")
            sys.modules["ace_lib"] = fake_ace
            try:
                path, fetched = get_or_fetch_dataset_fields(
                    "news18",
                    fields_root=root,
                )
            finally:
                if previous is None:
                    sys.modules.pop("ace_lib", None)
                else:
                    sys.modules["ace_lib"] = previous

            self.assertTrue(fetched)
            self.assertTrue(path.is_file())
            self.assertEqual(path.parent.name, "example-news--news18")
            self.assertEqual(path.parent.parent.name, "news")
            self.assertEqual(
                find_cached_dataset_fields("news18", fields_root=root),
                path,
            )
            fake_ace.get_datafields.assert_called_once()

    @patch("ace_lib.time.sleep")
    def test_datafields_retries_empty_json_response(self, sleep):
        invalid = Mock()
        invalid.status_code = 200
        invalid.headers = {"content-type": "text/html"}
        invalid.text = ""
        invalid.json.side_effect = ValueError("empty response")

        valid = Mock()
        valid.status_code = 200
        valid.headers = {"content-type": "application/json"}
        valid.text = '{"count": 1, "results": [{"id": "field_1"}]}'
        valid.json.return_value = {
            "count": 1,
            "results": [{"id": "field_1"}],
        }
        session = Mock()
        session.get.side_effect = [invalid, valid]

        fields = ace.get_datafields(session, dataset_id="pv47")

        self.assertEqual(fields["id"].tolist(), ["field_1"])
        self.assertEqual(session.get.call_count, 2)
        sleep.assert_called_once_with(1.0)

    @patch("ace_lib.time.sleep")
    def test_datafields_reports_non_json_response_details(self, sleep):
        invalid_responses = []
        for _ in range(3):
            response = Mock()
            response.status_code = 200
            response.headers = {"content-type": "text/html"}
            response.text = "<html>temporary gateway response</html>"
            response.json.side_effect = ValueError("not JSON")
            invalid_responses.append(response)
        session = Mock()
        session.get.side_effect = invalid_responses

        with self.assertRaisesRegex(
            RuntimeError,
            "dataset=pv47.*status=200.*content_type=text/html",
        ):
            ace.get_datafields(session, dataset_id="pv47")

        self.assertEqual(session.get.call_count, 3)
        self.assertEqual(sleep.call_count, 2)


if __name__ == "__main__":
    unittest.main()
