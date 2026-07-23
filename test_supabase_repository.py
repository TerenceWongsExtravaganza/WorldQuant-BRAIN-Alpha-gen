from types import SimpleNamespace
import unittest
from datetime import datetime, timezone

from alpha_orchestrator.models import (
    AlphaCandidate,
    BrainConfig,
    CompiledCandidate,
    ExpressionNode,
    NotificationCheckpoint,
    ResearchCampaign,
    HypothesisSpec,
    SettingsRecommendation,
    SimulationOutcome,
    settings_fingerprint,
)
from alpha_orchestrator.repository import (
    CampaignSchemaMissingError,
    GzipOutcomeArchiver,
    RawArchiveReference,
    SupabaseRepository,
)


class _Archiver:
    def archive(self, run_id, outcome):
        return RawArchiveReference(
            backend="supabase_storage",
            bucket="research-raw-results",
            path=f"{run_id}/{outcome.candidate_id}/archive.json.gz",
            sha256="c" * 64,
            original_bytes=1000,
            compressed_bytes=250,
        )


class _Storage:
    def __init__(self):
        self.created = False
        self.options = None
        self.files = {}
        self.bucket = None

    def get_bucket(self, bucket):
        if not self.created:
            raise RuntimeError("bucket not found")
        return {"id": bucket}

    def create_bucket(self, bucket, options=None):
        self.created = True
        self.options = options
        return {"name": bucket}

    def from_(self, bucket):
        self.bucket = bucket
        return self

    def upload(self, path, file, file_options=None):
        self.files[path] = file
        return {"path": path}

    def download(self, path):
        return self.files[path]


class _Table:
    def __init__(self, client, name):
        self.client = client
        self.name = name
        self.payload = None
        self.operation = None

    def insert(self, payload):
        self.payload = payload
        self.operation = "insert"
        return self

    def upsert(self, payload, on_conflict=None):
        self.payload = payload
        self.operation = "upsert"
        self.client.upserts.append((self.name, payload, on_conflict))
        return self

    def select(self, columns):
        self.operation = "select"
        self.client.queries.append(("select", self.name, columns))
        return self

    def update(self, payload):
        self.payload = payload
        self.operation = "update"
        return self

    def eq(self, column, value):
        self.client.queries.append(("eq", column, value))
        return self

    def order(self, column, desc=False):
        self.client.queries.append(("order", column, desc))
        return self

    def limit(self, value):
        self.client.queries.append(("limit", value))
        return self

    def execute(self):
        if self.name == "research_memory" and self.operation == "select":
            return SimpleNamespace(data=self.client.research_memory_rows)
        if self.operation == "update":
            self.client.updates.append((self.name, self.payload))
            return SimpleNamespace(data=self.payload)
        if not any(
            name == self.name and payload is self.payload
            for name, payload, _ in self.client.upserts
        ):
            self.client.inserts.append((self.name, self.payload))
        if self.name == "simulations":
            return SimpleNamespace(data=[{"id": 42}])
        if self.name == "research_setting_scorecards":
            return SimpleNamespace(data=self.client.setting_scorecards)
        if self.name == "research_generation_counters":
            return SimpleNamespace(data=self.client.generation_counters)
        if self.name == "research_notification_checkpoints":
            return SimpleNamespace(data=self.client.notification_checkpoints)
        return SimpleNamespace(data=self.payload)


class _Client:
    def __init__(self):
        self.inserts = []
        self.upserts = []
        self.queries = []
        self.setting_scorecards = []
        self.generation_counters = []
        self.notification_checkpoints = []
        self.research_memory_rows = []
        self.updates = []
        self.storage = _Storage()

    def table(self, name):
        return _Table(self, name)


class SupabaseRepositoryTests(unittest.TestCase):
    def test_missing_campaign_table_has_actionable_migration_error(self):
        class _MissingTable:
            def insert(self, payload):
                return self

            def execute(self):
                error = RuntimeError(
                    "Could not find the table "
                    "'public.research_campaigns' in the schema cache"
                )
                error.code = "PGRST205"
                raise error

        repository = SupabaseRepository.__new__(SupabaseRepository)
        repository.client = SimpleNamespace(
            table=lambda name: _MissingTable()
        )

        with self.assertRaisesRegex(
            CampaignSchemaMissingError,
            "supabase_campaigns.sql",
        ):
            repository.create_campaign(
                ResearchCampaign(
                    idea="Discover and improve a root hypothesis"
                )
            )

    def test_campaign_create_and_update_are_persisted(self):
        repository = SupabaseRepository.__new__(SupabaseRepository)
        repository.client = _Client()
        campaign = ResearchCampaign(
            idea="Iteratively test news sentiment implementations"
        )

        repository.create_campaign(campaign)
        campaign.rounds_completed = 1
        repository.update_campaign(campaign)

        inserts = dict(repository.client.inserts)
        self.assertEqual(
            inserts["research_campaigns"]["id"],
            campaign.id,
        )
        updates = [
            payload
            for table, payload in repository.client.updates
            if table == "research_campaigns"
        ]
        self.assertEqual(updates[-1]["rounds_completed"], 1)

    def test_research_memory_embeddings_are_backfilled(self):
        class _Embeddings:
            model = "gte-small"
            dimensions = 384

            def embed(self, text):
                return [0.5] * self.dimensions

        repository = SupabaseRepository.__new__(SupabaseRepository)
        repository.client = _Client()
        repository.client.research_memory_rows = [
            {
                "hypothesis_id": "hypothesis-1",
                "content": "Earnings information diffusion",
                "embedding_model": None,
                "embedding_dimensions": None,
            }
        ]
        repository.embedding_provider = _Embeddings()

        result = repository.backfill_research_memory_embeddings()

        self.assertEqual(result["updated"], 1)
        self.assertEqual(result["failed"], 0)
        update = repository.client.updates[0][1]
        self.assertEqual(update["embedding_model"], "gte-small")
        self.assertEqual(update["embedding_dimensions"], 384)
        self.assertEqual(len(update["embedding"]), 384)

    def test_raw_outcome_is_compressed_to_private_storage_and_restorable(self):
        client = _Client()
        archiver = GzipOutcomeArchiver(client=client)
        outcome = SimulationOutcome(
            candidate_id="candidate-archive",
            expression_hash="hash",
            fastexpr="rank(close)",
            alpha_id="alpha-archive",
            success=True,
            tests=[{"name": "LOW_SHARPE", "result": "PASS", "value": 2.0}],
        )

        reference = archiver.archive("run-archive", outcome)
        restored = archiver.restore(reference)

        self.assertEqual(reference.backend, "supabase_storage")
        self.assertLess(reference.compressed_bytes, reference.original_bytes)
        self.assertFalse(client.storage.options["public"])
        self.assertEqual(
            client.storage.options["allowed_mime_types"],
            ["application/gzip"],
        )
        self.assertEqual(restored, outcome)

    def test_raw_outcome_replaces_non_finite_values_with_null(self):
        client = _Client()
        archiver = GzipOutcomeArchiver(client=client)
        outcome = SimulationOutcome(
            candidate_id="candidate-nan",
            expression_hash="hash",
            fastexpr="rank(close)",
            alpha_id="alpha-nan",
            success=True,
            metrics={
                "sharpe": float("nan"),
                "fitness": float("inf"),
            },
        )

        reference = archiver.archive("run-nan", outcome)
        restored = archiver.restore(reference)

        self.assertIsNone(restored.metrics["sharpe"])
        self.assertIsNone(restored.metrics["fitness"])

    def test_hypothesis_writes_taxonomy_and_research_memory(self):
        class _Embeddings:
            model = "test-embedding"
            dimensions = 384

            def embed(self, text):
                self.text = text
                return [0.25] * 384

        repository = SupabaseRepository.__new__(SupabaseRepository)
        repository.client = _Client()
        repository.embedding_provider = _Embeddings()
        hypothesis = HypothesisSpec(
            title="Earnings surprise continuation",
            economic_rationale=(
                "Unexpected earnings information may diffuse slowly through prices."
            ),
            expected_direction="positive",
            research_domains=["earnings"],
            mechanisms=["surprise", "information_diffusion"],
            catalysts=["earnings_release"],
            data_concepts=["earnings surprise"],
            horizon_days=40,
            expected_turnover="medium",
            settings_recommendation=SettingsRecommendation(
                baseline=BrainConfig(),
                rationale=(
                    "Industry neutralization is the initial baseline for the "
                    "earnings information-diffusion hypothesis."
                ),
                evidence_summary=(
                    "No comparable setting evidence exists in this isolated test."
                ),
                evidence_label="insufficient",
            ),
            falsification_conditions=["Out-of-sample Sharpe is weak"],
            novelty_statement="No matching prior hypothesis was found.",
            candidate_budget=2,
        )

        repository.save_hypothesis(
            "56092940-2071-41e1-af05-f76c7e469b0c",
            hypothesis,
            BrainConfig(),
        )

        upserts = {name: payload for name, payload, _ in repository.client.upserts}
        self.assertEqual(upserts["hypotheses"]["title"], hypothesis.title)
        self.assertEqual(
            {row["term_slug"] for row in upserts["hypothesis_taxonomy"]},
            {
                "equities",
                "earnings",
                "surprise",
                "information_diffusion",
                "earnings_release",
            },
        )
        memory = upserts["research_memory"]
        self.assertEqual(memory["embedding_model"], "test-embedding")
        self.assertEqual(len(memory["embedding"]), 384)
        self.assertEqual(memory["research_domains"], ["earnings"])
        self.assertEqual(
            memory["baseline_settings"]["neutralization"],
            "INDUSTRY",
        )
        self.assertEqual(memory["settings_evidence_label"], "insufficient")

    def test_simulation_is_written_to_headline_and_normalized_tables(self):
        repository = SupabaseRepository.__new__(SupabaseRepository)
        repository.client = _Client()
        repository.raw_archiver = _Archiver()
        outcome = SimulationOutcome(
            candidate_id="be747af8-56da-435d-9f35-222f00f102d0",
            expression_hash="a" * 64,
            fastexpr="rank(close)",
            alpha_id="alpha-1",
            success=True,
            metrics={
                "sharpe": 1.5,
                "fitness": 1.2,
                "turnover": 0.3,
                "returns": 0.12,
                "drawdown": 0.04,
                "margin": 0.001,
                "optional_metric": float("nan"),
            },
            tests=[
                {
                    "name": "LOW_SHARPE",
                    "result": "PASS",
                    "value": 1.5,
                    "limit": 1.25,
                }
            ],
            raw_result={
                "yearly_stats": [
                    {
                        "year": "2025",
                        "stage": "TEST",
                        "sharpe": 1.5,
                        "optional_metric": float("inf"),
                    }
                ]
            },
        )

        repository.save_simulation(
            "56092940-2071-41e1-af05-f76c7e469b0c",
            outcome,
        )

        inserts = dict(repository.client.inserts)
        self.assertEqual(inserts["simulations"]["sharpe"], 1.5)
        self.assertIsNone(
            inserts["simulations"]["metrics"]["optional_metric"]
        )
        self.assertEqual(inserts["simulations"]["tests"], [])
        self.assertEqual(inserts["simulations"]["raw_result"], {})
        self.assertEqual(
            inserts["simulations"]["raw_archive_backend"],
            "supabase_storage",
        )
        self.assertEqual(inserts["simulation_tests"][0]["simulation_id"], 42)
        self.assertEqual(inserts["simulation_tests"][0]["payload"], {})
        self.assertEqual(
            inserts["simulation_yearly_stats"][0]["period_label"],
            "2025",
        )
        self.assertEqual(
            inserts["simulation_yearly_stats"][0]["metrics"],
            {
                "stage": "TEST",
                "sharpe": 1.5,
                "optional_metric": None,
            },
        )

    def test_candidate_writes_normalized_setting_dimensions(self):
        repository = SupabaseRepository.__new__(SupabaseRepository)
        repository.client = _Client()
        settings = BrainConfig(
            neutralization="MARKET",
            decay=5,
            truncation=0.05,
        )
        candidate = AlphaCandidate(
            hypothesis_id="d0b5975c-560f-481c-b112-00bb4232c12e",
            name="Market-neutral candidate",
            rationale="Test the expression under market neutralization.",
            expression=ExpressionNode(kind="field", field_id="close"),
            settings=settings,
            settings_role="alternative",
            settings_rationale=(
                "Changes only neutralization relative to the declared baseline."
            ),
            parent_candidate_id="d1bb9fb6-03fd-437a-8322-ae136ee780d2",
            iteration_number=2,
            variation_type="refine_promising",
            variation_rationale=(
                "Retain the signal and isolate the neutralization change."
            ),
        )
        compiled = CompiledCandidate(
            candidate=candidate,
            fastexpr="close",
            expression_hash="b" * 64,
            depth=1,
            node_count=1,
            dataset_ids=[],
            field_ids=["close"],
            operator_names=[],
        )

        repository.save_candidate(
            "56092940-2071-41e1-af05-f76c7e469b0c",
            compiled,
        )

        payload = dict(repository.client.inserts)["alpha_candidates"]
        self.assertEqual(payload["neutralization"], "MARKET")
        self.assertEqual(payload["decay"], 5)
        self.assertEqual(payload["truncation"], 0.05)
        self.assertEqual(payload["settings_role"], "alternative")
        self.assertEqual(payload["iteration_number"], 2)
        self.assertEqual(payload["variation_type"], "refine_promising")
        self.assertEqual(
            payload["parent_candidate_id"],
            "d1bb9fb6-03fd-437a-8322-ae136ee780d2",
        )
        self.assertEqual(
            payload["settings_fingerprint"],
            settings_fingerprint(settings),
        )

    def test_setting_scorecard_query_applies_context_filters(self):
        repository = SupabaseRepository.__new__(SupabaseRepository)
        repository.client = _Client()
        repository.client.setting_scorecards = [
            {
                "context_dimension": "research_domain",
                "context_term": "earnings",
                "setting_dimension": "neutralization",
                "setting_value": "INDUSTRY",
            }
        ]

        rows = repository.get_simulation_setting_scorecards(
            context_dimension="research_domain",
            context_term="earnings",
            setting_dimension="neutralization",
            region="USA",
        )

        self.assertEqual(rows[0]["setting_value"], "INDUSTRY")
        self.assertIn(
            ("eq", "context_term", "earnings"),
            repository.client.queries,
        )

    def test_generation_counters_and_notification_checkpoint(self):
        repository = SupabaseRepository.__new__(SupabaseRepository)
        repository.client = _Client()
        repository.client.generation_counters = [
            {
                "total_simulations": 12,
                "generated_alphas": 9,
                "research_runs": 3,
                "last_generated_at": "2026-07-23T10:00:00+00:00",
            }
        ]
        repository.client.notification_checkpoints = [
            {
                "channel": "telegram:research-progress",
                "last_notified_simulations": 10,
                "last_notified_alphas": 7,
                "notified_at": "2026-07-23T09:00:00+00:00",
                "telegram_message_id": 42,
            }
        ]

        counters = repository.get_generation_counters()
        checkpoint = repository.get_notification_checkpoint(
            "telegram:research-progress"
        )
        repository.save_notification_checkpoint(
            NotificationCheckpoint(
                channel="telegram:research-progress",
                last_notified_simulations=12,
                last_notified_alphas=9,
                notified_at=datetime(2026, 7, 23, 10, tzinfo=timezone.utc),
                telegram_message_id=43,
            )
        )

        self.assertEqual(counters.total_simulations, 12)
        self.assertEqual(counters.generated_alphas, 9)
        self.assertEqual(checkpoint.telegram_message_id, 42)
        checkpoint_upsert = next(
            payload
            for name, payload, _ in repository.client.upserts
            if name == "research_notification_checkpoints"
        )
        self.assertEqual(checkpoint_upsert["last_notified_simulations"], 12)
        self.assertEqual(checkpoint_upsert["telegram_message_id"], 43)


if __name__ == "__main__":
    unittest.main()
