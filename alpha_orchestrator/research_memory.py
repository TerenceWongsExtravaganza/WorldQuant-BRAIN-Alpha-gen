"""Deterministic research-memory summaries and optional text embeddings."""

from __future__ import annotations

import hashlib
import math
import os
from typing import Any, Protocol

from .models import BrainConfig, HypothesisSpec


EMBEDDING_DIMENSIONS = 384
DEFAULT_EMBEDDING_MODEL = "gte-small"
DEFAULT_EMBEDDING_FUNCTION = "research-embed"


def enum_values(values) -> list[str]:
    """Serialize enum-like values to stable taxonomy slugs."""

    return [str(getattr(value, "value", value)) for value in values]


def build_research_memory_content(
    hypothesis: HypothesisSpec,
    config: BrainConfig,
) -> str:
    """Create the canonical text embedded and indexed for one hypothesis."""

    recommendation = hypothesis.settings_recommendation
    baseline = recommendation.baseline
    alternatives = [
        (
            f"{settings.neutralization}; decay {settings.decay}; "
            f"truncation {settings.truncation}; pasteurization "
            f"{settings.pasteurization}; NaN handling {settings.nan_handling}; "
            f"max trade {settings.max_trade}"
        )
        for settings in recommendation.alternatives
    ]
    sections = [
        f"Title: {hypothesis.title}",
        f"Economic rationale: {hypothesis.economic_rationale}",
        f"Expected direction: {hypothesis.expected_direction}",
        f"Asset classes: {', '.join(enum_values(hypothesis.asset_classes))}",
        f"Research domains: {', '.join(enum_values(hypothesis.research_domains))}",
        f"Mechanisms: {', '.join(enum_values(hypothesis.mechanisms))}",
        f"Catalysts: {', '.join(enum_values(hypothesis.catalysts))}",
        f"Data concepts: {', '.join(hypothesis.data_concepts)}",
        f"Preferred data categories: {', '.join(hypothesis.preferred_categories)}",
        f"Horizon: {hypothesis.horizon_days} trading days",
        f"Expected turnover: {hypothesis.expected_turnover}",
        (
            "Recommended simulation settings: "
            f"neutralization {baseline.neutralization}; decay {baseline.decay}; "
            f"truncation {baseline.truncation}; pasteurization "
            f"{baseline.pasteurization}; test period {baseline.test_period}; "
            f"NaN handling {baseline.nan_handling}; max trade {baseline.max_trade}"
        ),
        (
            "Controlled settings alternatives: "
            + (" | ".join(alternatives) if alternatives else "none")
        ),
        f"Settings evidence: {recommendation.evidence_label}; "
        f"{recommendation.evidence_summary}",
        f"Settings rationale: {recommendation.rationale}",
        (
            "BRAIN configuration: "
            f"{baseline.instrument_type} {baseline.region} {baseline.universe} "
            f"delay {baseline.delay}"
        ),
        (
            "Initial settings context: "
            f"neutralization {config.neutralization}; decay {config.decay}; "
            f"truncation {config.truncation}"
        ),
        (
            "Falsification conditions: "
            + "; ".join(hypothesis.falsification_conditions)
        ),
        f"Novelty statement: {hypothesis.novelty_statement}",
    ]
    return "\n".join(sections)


def content_hash(content: str) -> str:
    return hashlib.sha256(content.encode("utf-8")).hexdigest()


def taxonomy_rows(hypothesis: HypothesisSpec) -> list[dict[str, object]]:
    """Return normalized, pre-simulation taxonomy assignments."""

    rows: list[dict[str, object]] = []
    assignments = {
        "asset_class": enum_values(hypothesis.asset_classes),
        "research_domain": enum_values(hypothesis.research_domains),
        "mechanism": enum_values(hypothesis.mechanisms),
        "catalyst": enum_values(hypothesis.catalysts),
    }
    for dimension, slugs in assignments.items():
        for slug in slugs:
            rows.append(
                {
                    "hypothesis_id": hypothesis.id,
                    "dimension": dimension,
                    "term_slug": slug,
                    "source": "planner",
                    "confidence": 1.0,
                    "classification_version": hypothesis.classification_version,
                }
            )
    return rows


class EmbeddingProvider(Protocol):
    model: str
    dimensions: int

    def embed(self, text: str) -> list[float]: ...


class SupabaseEmbeddingProvider:
    """Generate embeddings through the private Supabase Edge Function."""

    def __init__(
        self,
        *,
        client: Any,
        model: str = DEFAULT_EMBEDDING_MODEL,
        dimensions: int = EMBEDDING_DIMENSIONS,
        function_name: str = DEFAULT_EMBEDDING_FUNCTION,
    ) -> None:
        self.client = client
        self.model = model
        self.dimensions = dimensions
        self.function_name = function_name

    @classmethod
    def from_client(cls, client: Any) -> "SupabaseEmbeddingProvider | None":
        enabled = os.environ.get("RESEARCH_EMBEDDINGS_ENABLED", "true").lower()
        if enabled in {"0", "false", "no", "off"}:
            return None
        return cls(
            client=client,
            function_name=(
                os.environ.get("RESEARCH_EMBEDDING_FUNCTION", "").strip()
                or DEFAULT_EMBEDDING_FUNCTION
            ),
        )

    def embed(self, text: str) -> list[float]:
        response = self.client.functions.invoke(
            self.function_name,
            invoke_options={
                "body": {"input": text},
                "responseType": "json",
            },
        )
        if not isinstance(response, dict):
            raise RuntimeError("Supabase embedding function returned no JSON object")
        if response.get("model") != self.model:
            raise ValueError("Supabase embedding function returned an unknown model")
        vector = response.get("embedding")
        if not isinstance(vector, list):
            raise RuntimeError("Supabase embedding function returned no vector")
        if len(vector) != self.dimensions:
            raise ValueError(
                f"embedding has {len(vector)} dimensions; expected {self.dimensions}"
            )
        values = [float(value) for value in vector]
        if not all(math.isfinite(value) for value in values):
            raise ValueError("embedding contains a non-finite value")
        return values
