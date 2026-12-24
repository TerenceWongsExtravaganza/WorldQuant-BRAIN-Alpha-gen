"""Research persistence with Supabase and local JSONL implementations."""

from __future__ import annotations

import gzip
import hashlib
import json
import logging
import math
import os
import tempfile
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Protocol

from pydantic import BaseModel

from .models import (
    BrainConfig,
    ResearchCampaign,
    CompiledCandidate,
    EvaluationDecision,
    GenerationCounters,
    HypothesisSpec,
    NotificationCheckpoint,
    ResearchRun,
    RunStatus,
    SimulationOutcome,
    settings_fingerprint,
)
from .research_memory import (
    EMBEDDING_DIMENSIONS,
    EmbeddingProvider,
    SupabaseEmbeddingProvider,
    build_research_memory_content,
    content_hash,
    enum_values,
    taxonomy_rows,
)


logger = logging.getLogger(__name__)
RAW_ARCHIVE_BUCKET = "research-raw-results"
RAW_ARCHIVE_MAX_BYTES = 10 * 1024 * 1024
CAMPAIGN_MIGRATION_PATH = (
    Path(__file__).resolve().parents[1] / "sql" / "08_campaigns.sql"
)


class CampaignSchemaMissingError(RuntimeError):
    """Raised when Supabase has not received the campaign migration."""


def _raise_campaign_schema_error(exc: Exception) -> None:
    """Translate PostgREST's missing-table response into a useful remedy."""

    code = getattr(exc, "code", None)
    message = str(exc)
    if code is None and getattr(exc, "args", None):
        first = exc.args[0]
        if isinstance(first, dict):
            code = first.get("code")
            message = str(first.get("message") or message)
    if code == "PGRST205" and "research_campaigns" in message:
        raise CampaignSchemaMissingError(
            "Supabase campaign schema is not installed. Run the complete "
            f"{CAMPAIGN_MIGRATION_PATH} file in the Supabase SQL Editor, "
            "then retry the campaign."
        ) from exc
    raise exc


def _serialize(value: Any) -> Any:
    if isinstance(value, BaseModel):
        return _serialize(value.model_dump(mode="json"))
    if isinstance(value, datetime):
        return value.isoformat()
    if isinstance(value, dict):
        return {str(key): _serialize(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [_serialize(item) for item in value]
    if isinstance(value, float):
        return value if math.isfinite(value) else None
    if type(value).__module__.startswith("numpy") and hasattr(value, "item"):
        return _serialize(value.item())
    return value


def _optional_float(value: Any) -> float | None:
    """Return a finite numeric metric or None for missing/non-numeric values."""

    if value is None or isinstance(value, bool):
        return None
    try:
        number = float(value)
    except (TypeError, ValueError):
        return None
    return number if number == number and abs(number) != float("inf") else None


def _first_present(record: dict[str, Any], *keys: str) -> Any:
    for key in keys:
        if key in record and record[key] is not None:
            return record[key]
    return None


def _compact_test_payload(record: dict[str, Any]) -> dict[str, Any]:
    """Retain only non-null test fields not represented by normalized columns."""

    normalized = {
        "name",
        "result",
        "value",
        "limit",
        "threshold",
        "alpha_id",
    }
    return {
        key: _serialize(value)
        for key, value in record.items()
        if key not in normalized and value is not None
    }


def _compact_yearly_metrics(record: dict[str, Any]) -> dict[str, Any]:
    """Remove lineage/period fields already normalized on the parent row."""

    normalized = {"year", "date", "period", "name", "alpha_id"}
    return {
        key: _serialize(value)
        for key, value in record.items()
        if key not in normalized and value is not None
    }


@dataclass(frozen=True)
class RawArchiveReference:
    backend: str
    path: str
    sha256: str
    original_bytes: int
    compressed_bytes: int
    bucket: str | None = None

    def as_payload(self) -> dict[str, Any]:
        return {
            "backend": self.backend,
            "bucket": self.bucket,
            "path": self.path,
            "sha256": self.sha256,
            "original_bytes": self.original_bytes,
            "compressed_bytes": self.compressed_bytes,
            "compression": "gzip",
        }

    def as_columns(self) -> dict[str, Any]:
        return {
            "raw_archive_backend": self.backend,
            "raw_archive_bucket": self.bucket,
            "raw_archive_path": self.path,
            "raw_archive_sha256": self.sha256,
            "raw_archive_original_bytes": self.original_bytes,
            "raw_archive_compressed_bytes": self.compressed_bytes,
            "raw_archive_compression": "gzip",
            "raw_archived_at": datetime.now(timezone.utc).isoformat(),
        }


class GzipOutcomeArchiver:
    """Archive complete outcomes outside Postgres before compact persistence."""

    def __init__(
        self,
        *,
        client: Any | None = None,
        local_root: Path | str = Path("research_runs/raw"),
        bucket: str = RAW_ARCHIVE_BUCKET,
    ) -> None:
        self.client = client
        self.local_root = Path(local_root)
        self.bucket = bucket
        self._bucket_ready = False

    @staticmethod
    def _encoded(outcome: SimulationOutcome) -> tuple[bytes, bytes, str]:
        raw = json.dumps(
            _serialize(outcome),
            sort_keys=True,
            separators=(",", ":"),
            allow_nan=False,
        ).encode("utf-8")
        compressed = gzip.compress(raw, compresslevel=9, mtime=0)
        return raw, compressed, hashlib.sha256(raw).hexdigest()

    def archive(
        self,
        run_id: str,
        outcome: SimulationOutcome,
    ) -> RawArchiveReference:
        raw, compressed, digest = self._encoded(outcome)
        relative_path = (
            f"{run_id}/{outcome.candidate_id}/{digest}.json.gz"
        )
        if self.client is not None:
            try:
                self._ensure_bucket()
                self.client.storage.from_(self.bucket).upload(
                    path=relative_path,
                    file=compressed,
                    file_options={
                        "content-type": "application/gzip",
                        "upsert": "true",
                    },
                )
                return RawArchiveReference(
                    backend="supabase_storage",
                    bucket=self.bucket,
                    path=relative_path,
                    sha256=digest,
                    original_bytes=len(raw),
                    compressed_bytes=len(compressed),
                )
            except Exception as exc:
                logger.warning(
                    "Supabase raw archive failed; using local gzip fallback: %s",
                    exc,
                )
        return self._archive_locally(relative_path, raw, compressed, digest)

    def restore(self, reference: RawArchiveReference) -> SimulationOutcome:
        """Restore and integrity-check one archived outcome."""

        if reference.backend == "supabase_storage":
            if self.client is None or not reference.bucket:
                raise ValueError("Supabase client and bucket are required")
            compressed = self.client.storage.from_(reference.bucket).download(
                reference.path
            )
        elif reference.backend == "local_gzip":
            compressed = Path(reference.path).read_bytes()
        else:
            raise ValueError(f"unsupported archive backend: {reference.backend}")
        raw = gzip.decompress(compressed)
        if hashlib.sha256(raw).hexdigest() != reference.sha256:
            raise ValueError("raw archive checksum mismatch")
        if len(raw) != reference.original_bytes:
            raise ValueError("raw archive size mismatch")
        return SimulationOutcome.model_validate_json(raw)

    def _ensure_bucket(self) -> None:
        if self._bucket_ready:
            return
        try:
            self.client.storage.get_bucket(self.bucket)
        except Exception:
            try:
                self.client.storage.create_bucket(
                    self.bucket,
                    options={
                        "public": False,
                        "allowed_mime_types": ["application/gzip"],
                        "file_size_limit": RAW_ARCHIVE_MAX_BYTES,
                    },
                )
            except Exception:
                self.client.storage.get_bucket(self.bucket)
        self._bucket_ready = True

    def _archive_locally(
        self,
        relative_path: str,
        raw: bytes,
        compressed: bytes,
        digest: str,
    ) -> RawArchiveReference:
        target = self.local_root / relative_path
        target.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.NamedTemporaryFile(
            dir=target.parent,
            prefix=f".{target.name}.",
            delete=False,
        ) as temporary:
            temporary.write(compressed)
            temporary.flush()
            os.fsync(temporary.fileno())
            temporary_path = Path(temporary.name)
        os.chmod(temporary_path, 0o600)
        os.replace(temporary_path, target)
        return RawArchiveReference(
            backend="local_gzip",
            path=str(target),
            sha256=digest,
            original_bytes=len(raw),
            compressed_bytes=len(compressed),
        )


class ResearchRepository(Protocol):
    def create_campaign(self, campaign: ResearchCampaign) -> None: ...
    def update_campaign(self, campaign: ResearchCampaign) -> None: ...
    def create_run(self, run: ResearchRun) -> None: ...
    def update_run(self, run_id: str, status: RunStatus, **values: Any) -> None: ...
    def save_hypothesis(
        self,
        run_id: str,
        hypothesis: HypothesisSpec,
        config: BrainConfig,
    ) -> None: ...
    def save_candidate(
        self,
        run_id: str,
        candidate: CompiledCandidate,
    ) -> None: ...
    def save_simulation(self, run_id: str, outcome: SimulationOutcome) -> None: ...
    def save_evaluation(self, run_id: str, decision: EvaluationDecision) -> None: ...
    def save_event(self, run_id: str, event_type: str, payload: Any) -> None: ...
    def search_research_memory(
        self,
        query: str,
        *,
        config: BrainConfig | None = None,
        limit: int = 10,
        research_domain: str | None = None,
        mechanism: str | None = None,
    ) -> list[dict[str, Any]]: ...
    def get_research_area_scorecards(
        self,
        *,
        dimension: str | None = None,
        region: str | None = None,
        limit: int = 20,
    ) -> list[dict[str, Any]]: ...
    def get_simulation_setting_scorecards(
        self,
        *,
        context_dimension: str,
        context_term: str | None = None,
        setting_dimension: str | None = None,
        region: str | None = None,
        limit: int = 30,
    ) -> list[dict[str, Any]]: ...
    def get_generation_counters(self) -> GenerationCounters: ...
    def get_notification_checkpoint(
        self,
        channel: str,
    ) -> NotificationCheckpoint | None: ...
    def save_notification_checkpoint(
        self,
        checkpoint: NotificationCheckpoint,
    ) -> None: ...


class JsonlRepository:
    """Append-only local fallback retaining every success and failure."""

    def __init__(self, path: Path | str = Path("research_runs/events.jsonl")) -> None:
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        local_root = (
            os.environ.get("RESEARCH_RAW_ARCHIVE_DIR", "").strip()
            or str(self.path.parent / "raw")
        )
        self.raw_archiver = GzipOutcomeArchiver(local_root=local_root)

    def _write(self, event: str, run_id: str, payload: Any) -> None:
        record = {
            "event": event,
            "run_id": run_id,
            "recorded_at": datetime.now(timezone.utc).isoformat(),
            "payload": _serialize(payload),
        }
        with self.path.open("a", encoding="utf-8") as file:
            file.write(
                json.dumps(record, sort_keys=True, allow_nan=False) + "\n"
            )

    def _records(self) -> list[dict[str, Any]]:
        if not self.path.exists():
            return []
        records: list[dict[str, Any]] = []
        with self.path.open(encoding="utf-8") as file:
            for line_number, line in enumerate(file, start=1):
                if not line.strip():
                    continue
                try:
                    record = json.loads(line)
                except json.JSONDecodeError:
                    logger.warning(
                        "Skipping invalid JSONL record %s:%s",
                        self.path,
                        line_number,
                    )
                    continue
                if isinstance(record, dict):
                    records.append(record)
        return records

    def create_run(self, run: ResearchRun) -> None:
        self._write("run.created", run.id, run)

    def create_campaign(self, campaign: ResearchCampaign) -> None:
        self._write("campaign.created", campaign.id, campaign)

    def update_campaign(self, campaign: ResearchCampaign) -> None:
        self._write("campaign.updated", campaign.id, campaign)

    def update_run(self, run_id: str, status: RunStatus, **values: Any) -> None:
        self._write("run.updated", run_id, {"status": status.value, **values})

    def save_hypothesis(
        self,
        run_id: str,
        hypothesis: HypothesisSpec,
        config: BrainConfig,
    ) -> None:
        self._write(
            "hypothesis.saved",
            run_id,
            {
                "hypothesis": hypothesis,
                "config": config,
                "research_memory_content": build_research_memory_content(
                    hypothesis,
                    config,
                ),
                "taxonomy": taxonomy_rows(hypothesis),
            },
        )

    def save_candidate(self, run_id: str, candidate: CompiledCandidate) -> None:
        self._write("candidate.saved", run_id, candidate)

    def save_simulation(self, run_id: str, outcome: SimulationOutcome) -> None:
        archive = self.raw_archiver.archive(run_id, outcome)
        self._write(
            "simulation.saved",
            run_id,
            {
                "candidate_id": outcome.candidate_id,
                "expression_hash": outcome.expression_hash,
                "fastexpr": outcome.fastexpr,
                "alpha_id": outcome.alpha_id,
                "success": outcome.success,
                "metrics": outcome.metrics,
                "archive": archive.as_payload(),
            },
        )

    def save_evaluation(self, run_id: str, decision: EvaluationDecision) -> None:
        self._write("evaluation.saved", run_id, decision)

    def save_event(self, run_id: str, event_type: str, payload: Any) -> None:
        self._write(event_type, run_id, payload)

    def search_research_memory(
        self,
        query: str,
        *,
        config: BrainConfig | None = None,
        limit: int = 10,
        research_domain: str | None = None,
        mechanism: str | None = None,
    ) -> list[dict[str, Any]]:
        return []

    def get_research_area_scorecards(
        self,
        *,
        dimension: str | None = None,
        region: str | None = None,
        limit: int = 20,
    ) -> list[dict[str, Any]]:
        return []

    def get_simulation_setting_scorecards(
        self,
        *,
        context_dimension: str,
        context_term: str | None = None,
        setting_dimension: str | None = None,
        region: str | None = None,
        limit: int = 30,
    ) -> list[dict[str, Any]]:
        return []

    def get_generation_counters(self) -> GenerationCounters:
        simulation_keys: set[str] = set()
        alpha_ids: set[str] = set()
        run_ids: set[str] = set()
        last_generated_at: datetime | None = None

        for record in self._records():
            if record.get("event") != "simulation.saved":
                continue
            payload = record.get("payload") or {}
            if not isinstance(payload, dict):
                continue
            candidate_id = str(payload.get("candidate_id") or "").strip()
            alpha_id = str(payload.get("alpha_id") or "").strip()
            if not candidate_id and not alpha_id:
                continue
            simulation_keys.add(
                f"candidate:{candidate_id}" if candidate_id else f"alpha:{alpha_id}"
            )
            if alpha_id:
                alpha_ids.add(alpha_id)
            run_id = str(record.get("run_id") or "").strip()
            if run_id:
                run_ids.add(run_id)
            try:
                recorded_at = datetime.fromisoformat(
                    str(record.get("recorded_at") or "")
                )
            except ValueError:
                continue
            if last_generated_at is None or recorded_at > last_generated_at:
                last_generated_at = recorded_at

        return GenerationCounters(
            total_simulations=len(simulation_keys),
            generated_alphas=len(alpha_ids),
            research_runs=len(run_ids),
            last_generated_at=last_generated_at,
        )

    def get_notification_checkpoint(
        self,
        channel: str,
    ) -> NotificationCheckpoint | None:
        checkpoint: NotificationCheckpoint | None = None
        for record in self._records():
            if record.get("event") != "notification.checkpoint":
                continue
            payload = record.get("payload")
            if not isinstance(payload, dict) or payload.get("channel") != channel:
                continue
            try:
                checkpoint = NotificationCheckpoint.model_validate(payload)
            except ValueError:
                logger.warning("Skipping invalid notification checkpoint in %s", self.path)
        return checkpoint

    def save_notification_checkpoint(
        self,
        checkpoint: NotificationCheckpoint,
    ) -> None:
        self._write("notification.checkpoint", "system", checkpoint)


class SupabaseRepository:
    """Service-role repository. Never expose its key to an LLM tool."""

    def __init__(
        self,
        url: str,
        key: str,
        *,
        embedding_provider: EmbeddingProvider | None = None,
    ) -> None:
        from supabase import create_client

        self.client = create_client(url, key)
        self.embedding_provider = embedding_provider
        self.raw_archiver = GzipOutcomeArchiver(
            client=self.client,
            local_root=(
                os.environ.get("RESEARCH_RAW_ARCHIVE_DIR", "").strip()
                or "research_runs/raw"
            ),
            bucket=(
                os.environ.get("RESEARCH_RAW_ARCHIVE_BUCKET", "").strip()
                or RAW_ARCHIVE_BUCKET
            ),
        )

    @classmethod
    def from_env(cls) -> "SupabaseRepository":
        url = os.environ.get("SUPABASE_URL", "").strip()
        key = (
            os.environ.get("SUPABASE_SERVICE_ROLE_KEY", "").strip()
            or os.environ.get("SUPABASE_SECRET_KEY", "").strip()
        )
        if not url or not key:
            raise ValueError(
                "SUPABASE_URL and SUPABASE_SERVICE_ROLE_KEY are required"
            )
        repository = cls(url, key)
        repository.embedding_provider = SupabaseEmbeddingProvider.from_client(
            repository.client
        )
        return repository

    def create_run(self, run: ResearchRun) -> None:
        payload = run.model_dump(mode="json")
        self.client.table("research_runs").insert(payload).execute()

    def create_campaign(self, campaign: ResearchCampaign) -> None:
        try:
            self.client.table("research_campaigns").insert(
                campaign.model_dump(mode="json")
            ).execute()
        except Exception as exc:
            _raise_campaign_schema_error(exc)

    def update_campaign(self, campaign: ResearchCampaign) -> None:
        payload = campaign.model_dump(
            mode="json",
            exclude={"id", "created_at"},
        )
        payload["updated_at"] = datetime.now(timezone.utc).isoformat()
        try:
            self.client.table("research_campaigns").update(payload).eq(
                "id",
                campaign.id,
            ).execute()
        except Exception as exc:
            _raise_campaign_schema_error(exc)

    def update_run(self, run_id: str, status: RunStatus, **values: Any) -> None:
        payload = {
            "status": status.value,
            "updated_at": datetime.now(timezone.utc).isoformat(),
            **_serialize(values),
        }
        self.client.table("research_runs").update(payload).eq("id", run_id).execute()

    def _embedding(self, text: str) -> tuple[list[float] | None, str | None]:
        provider = getattr(self, "embedding_provider", None)
        if provider is None:
            return None, None
        if provider.dimensions != EMBEDDING_DIMENSIONS:
            raise ValueError(
                f"research-memory embeddings require {EMBEDDING_DIMENSIONS} "
                f"dimensions, not {provider.dimensions}"
            )
        try:
            return provider.embed(text), provider.model
        except Exception as exc:
            logger.warning("Could not generate research-memory embedding: %s", exc)
            return None, provider.model

    def save_hypothesis(
        self,
        run_id: str,
        hypothesis: HypothesisSpec,
        config: BrainConfig,
    ) -> None:
        self.client.table("hypotheses").upsert(
            {
                "id": hypothesis.id,
                "run_id": run_id,
                "title": hypothesis.title,
                "payload": hypothesis.model_dump(mode="json"),
            },
            on_conflict="id",
        ).execute()

        tags = taxonomy_rows(hypothesis)
        if tags:
            self.client.table("hypothesis_taxonomy").upsert(
                tags,
                on_conflict="hypothesis_id,dimension,term_slug",
            ).execute()

        content = build_research_memory_content(hypothesis, config)
        embedding, embedding_model = self._embedding(content)
        self.client.table("research_memory").upsert(
            {
                "hypothesis_id": hypothesis.id,
                "run_id": run_id,
                "content": content,
                "content_hash": content_hash(content),
                "embedding": embedding,
                "embedding_model": embedding_model,
                "embedding_dimensions": (
                    EMBEDDING_DIMENSIONS if embedding is not None else None
                ),
                "classification_version": hypothesis.classification_version,
                "asset_classes": enum_values(hypothesis.asset_classes),
                "research_domains": enum_values(hypothesis.research_domains),
                "mechanisms": enum_values(hypothesis.mechanisms),
                "catalysts": enum_values(hypothesis.catalysts),
                "data_concepts": hypothesis.data_concepts,
                "preferred_categories": hypothesis.preferred_categories,
                "region": config.region,
                "universe": config.universe,
                "delay": config.delay,
                "horizon_days": hypothesis.horizon_days,
                "expected_turnover": hypothesis.expected_turnover,
                "neutralization": hypothesis.neutralization,
                "baseline_settings": hypothesis.settings_recommendation.baseline.model_dump(
                    mode="json"
                ),
                "settings_evidence_label": (
                    hypothesis.settings_recommendation.evidence_label
                ),
                "settings_evidence_summary": (
                    hypothesis.settings_recommendation.evidence_summary
                ),
                "settings_rationale": hypothesis.settings_recommendation.rationale,
                "updated_at": datetime.now(timezone.utc).isoformat(),
            },
            on_conflict="hypothesis_id",
        ).execute()

    def save_candidate(self, run_id: str, candidate: CompiledCandidate) -> None:
        settings = candidate.candidate.settings
        self.client.table("alpha_candidates").insert(
            {
                "id": candidate.candidate.id,
                "run_id": run_id,
                "hypothesis_id": candidate.candidate.hypothesis_id,
                "expression_hash": candidate.expression_hash,
                "fastexpr": candidate.fastexpr,
                "dataset_ids": candidate.dataset_ids,
                "field_ids": candidate.field_ids,
                "operator_names": candidate.operator_names,
                "settings": settings.model_dump(mode="json"),
                "settings_fingerprint": settings_fingerprint(settings),
                "settings_role": candidate.candidate.settings_role,
                "settings_rationale": candidate.candidate.settings_rationale,
                "parent_candidate_id": candidate.candidate.parent_candidate_id,
                "iteration_number": candidate.candidate.iteration_number,
                "variation_type": candidate.candidate.variation_type,
                "variation_rationale": candidate.candidate.variation_rationale,
                "instrument_type": settings.instrument_type,
                "region": settings.region,
                "universe": settings.universe,
                "delay": settings.delay,
                "decay": settings.decay,
                "neutralization": settings.neutralization,
                "truncation": settings.truncation,
                "pasteurization": settings.pasteurization,
                "test_period": settings.test_period,
                "unit_handling": settings.unit_handling,
                "nan_handling": settings.nan_handling,
                "max_trade": settings.max_trade,
                "average_field_user_count": candidate.average_field_user_count,
                "average_field_alpha_count": candidate.average_field_alpha_count,
                "payload": candidate.model_dump(mode="json"),
            }
        ).execute()

    def save_simulation(self, run_id: str, outcome: SimulationOutcome) -> None:
        metrics = _serialize(outcome.metrics)
        archiver = getattr(self, "raw_archiver", None)
        if archiver is None:
            raise RuntimeError(
                "raw outcome archiver is required before compact persistence"
            )
        archive = archiver.archive(run_id, outcome)
        response = (
            self.client.table("simulations")
            .insert(
                {
                    "run_id": run_id,
                    "candidate_id": outcome.candidate_id,
                    "alpha_id": outcome.alpha_id,
                    "success": outcome.success,
                    "sharpe": _optional_float(metrics.get("sharpe")),
                    "fitness": _optional_float(metrics.get("fitness")),
                    "turnover": _optional_float(metrics.get("turnover")),
                    "returns": _optional_float(metrics.get("returns")),
                    "drawdown": _optional_float(metrics.get("drawdown")),
                    "margin": _optional_float(metrics.get("margin")),
                    "metrics": metrics,
                    "tests": [],
                    "train": {},
                    "test": {},
                    "raw_result": {},
                    **archive.as_columns(),
                }
            )
            .execute()
        )
        inserted = response.data or []
        if not inserted:
            raise RuntimeError("Supabase did not return the inserted simulation ID")
        simulation_id = inserted[0]["id"]

        test_rows = []
        for test in outcome.tests:
            test_rows.append(
                {
                    "simulation_id": simulation_id,
                    "name": str(test.get("name") or "UNKNOWN"),
                    "result": (
                        str(test["result"]) if test.get("result") is not None else None
                    ),
                    "value": _serialize(test.get("value")),
                    "test_limit": _serialize(
                        _first_present(test, "limit", "threshold")
                    ),
                    "payload": _compact_test_payload(test),
                }
            )
        if test_rows:
            self.client.table("simulation_tests").insert(test_rows).execute()

        yearly_stats = outcome.raw_result.get("yearly_stats") or []
        if isinstance(yearly_stats, dict):
            yearly_stats = [yearly_stats]
        yearly_rows = []
        for record in yearly_stats:
            if not isinstance(record, dict):
                continue
            period = _first_present(record, "year", "date", "period", "name")
            yearly_rows.append(
                {
                    "simulation_id": simulation_id,
                    "period_label": str(period) if period is not None else None,
                    "metrics": _compact_yearly_metrics(record),
                }
            )
        if yearly_rows:
            self.client.table("simulation_yearly_stats").insert(yearly_rows).execute()

    def save_evaluation(self, run_id: str, decision: EvaluationDecision) -> None:
        self.client.table("evaluations").insert(
            {
                "run_id": run_id,
                "candidate_id": decision.candidate_id,
                "alpha_id": decision.alpha_id,
                "accepted": decision.accepted,
                "status": decision.status.value,
                "reasons": decision.reasons,
                "metrics": _serialize(decision.metrics),
                "evaluator_version": decision.evaluator_version,
                "thresholds": _serialize(decision.thresholds),
            }
        ).execute()

    def save_event(self, run_id: str, event_type: str, payload: Any) -> None:
        self.client.table("agent_events").insert(
            {
                "run_id": run_id,
                "event_type": event_type,
                "payload": _serialize(payload),
            }
        ).execute()

    def search_research_memory(
        self,
        query: str,
        *,
        config: BrainConfig | None = None,
        limit: int = 10,
        research_domain: str | None = None,
        mechanism: str | None = None,
    ) -> list[dict[str, Any]]:
        embedding, _ = self._embedding(query)
        response = self.client.rpc(
            "search_research_memory",
            {
                "query_text": query,
                "query_embedding": embedding,
                "match_count": min(max(limit, 1), 50),
                "filter_region": config.region if config else None,
                "filter_universe": config.universe if config else None,
                "filter_domain": research_domain,
                "filter_mechanism": mechanism,
            },
        ).execute()
        return list(response.data or [])

    def backfill_research_memory_embeddings(
        self,
        *,
        force: bool = False,
    ) -> dict[str, int]:
        provider = getattr(self, "embedding_provider", None)
        if provider is None:
            raise RuntimeError("Supabase research embeddings are disabled")
        response = (
            self.client.table("research_memory")
            .select(
                "hypothesis_id,content,embedding_model,embedding_dimensions"
            )
            .execute()
        )
        rows = list(response.data or [])
        updated = 0
        skipped = 0
        failed = 0
        for row in rows:
            current = (
                row.get("embedding_model") == provider.model
                and row.get("embedding_dimensions") == provider.dimensions
            )
            if current and not force:
                skipped += 1
                continue
            try:
                embedding = provider.embed(str(row["content"]))
                (
                    self.client.table("research_memory")
                    .update(
                        {
                            "embedding": embedding,
                            "embedding_model": provider.model,
                            "embedding_dimensions": provider.dimensions,
                            "updated_at": datetime.now(timezone.utc).isoformat(),
                        }
                    )
                    .eq("hypothesis_id", row["hypothesis_id"])
                    .execute()
                )
                updated += 1
            except Exception as exc:
                failed += 1
                logger.warning(
                    "Could not backfill embedding for hypothesis %s: %s",
                    row.get("hypothesis_id"),
                    exc,
                )
        return {
            "rows": len(rows),
            "updated": updated,
            "skipped": skipped,
            "failed": failed,
        }

    def get_research_area_scorecards(
        self,
        *,
        dimension: str | None = None,
        region: str | None = None,
        limit: int = 20,
    ) -> list[dict[str, Any]]:
        query = self.client.table("research_area_scorecards").select("*")
        if dimension:
            query = query.eq("dimension", dimension)
        if region:
            query = query.eq("region", region)
        response = (
            query.order("sample_confidence", desc=True)
            .order("hypothesis_count", desc=True)
            .limit(min(max(limit, 1), 100))
            .execute()
        )
        return list(response.data or [])

    def get_simulation_setting_scorecards(
        self,
        *,
        context_dimension: str,
        context_term: str | None = None,
        setting_dimension: str | None = None,
        region: str | None = None,
        limit: int = 30,
    ) -> list[dict[str, Any]]:
        query = (
            self.client.table("research_setting_scorecards")
            .select("*")
            .eq("context_dimension", context_dimension)
        )
        if context_term:
            query = query.eq("context_term", context_term)
        if setting_dimension:
            query = query.eq("setting_dimension", setting_dimension)
        if region:
            query = query.eq("region", region)
        response = (
            query.order("sample_confidence", desc=True)
            .order("evaluated_hypothesis_count", desc=True)
            .limit(min(max(limit, 1), 100))
            .execute()
        )
        return list(response.data or [])

    def get_generation_counters(self) -> GenerationCounters:
        response = (
            self.client.table("research_generation_counters")
            .select("*")
            .limit(1)
            .execute()
        )
        rows = list(response.data or [])
        return (
            GenerationCounters.model_validate(rows[0])
            if rows
            else GenerationCounters()
        )

    def get_notification_checkpoint(
        self,
        channel: str,
    ) -> NotificationCheckpoint | None:
        response = (
            self.client.table("research_notification_checkpoints")
            .select("*")
            .eq("channel", channel)
            .limit(1)
            .execute()
        )
        rows = list(response.data or [])
        return (
            NotificationCheckpoint.model_validate(rows[0])
            if rows
            else None
        )

    def save_notification_checkpoint(
        self,
        checkpoint: NotificationCheckpoint,
    ) -> None:
        payload = checkpoint.model_dump(mode="json")
        payload["updated_at"] = datetime.now(timezone.utc).isoformat()
        self.client.table("research_notification_checkpoints").upsert(
            payload,
            on_conflict="channel",
        ).execute()


def repository_from_env() -> ResearchRepository:
    if os.environ.get("SUPABASE_URL") and (
        os.environ.get("SUPABASE_SERVICE_ROLE_KEY") or os.environ.get("SUPABASE_KEY")
    ):
        return SupabaseRepository.from_env()
    return JsonlRepository()
