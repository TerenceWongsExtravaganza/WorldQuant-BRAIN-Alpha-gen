"""Run one deterministic BRAIN smoke-test through the full research pipeline."""

from __future__ import annotations

import json
from pathlib import Path

from alpha_orchestrator.catalog import CatalogService
from alpha_orchestrator.env import load_dotenv
from alpha_orchestrator.manager import AlphaResearchOrchestrator
from alpha_orchestrator.models import (
    AlphaCandidate,
    BrainConfig,
    ExpressionNode,
    HypothesisSpec,
    ResearchProposal,
    SettingsRecommendation,
    SimulationPolicy,
)
from alpha_orchestrator.repository import repository_from_env


OUTPUT_PATH = Path("research_runs/test_simulation_result.json")


def field(field_id: str) -> ExpressionNode:
    return ExpressionNode(kind="field", field_id=field_id)


def literal(value) -> ExpressionNode:
    return ExpressionNode(kind="literal", literal=value)


def operator(name: str, *arguments: ExpressionNode) -> ExpressionNode:
    return ExpressionNode(
        kind="operator",
        operator=name,
        arguments=list(arguments),
    )


def main(argv: list[str] | None = None) -> int:
    del argv  # the smoke test takes no options
    load_dotenv()
    import ace_lib as ace

    session = ace.start_session()
    config = BrainConfig(test_period="P2Y")
    catalog = CatalogService(session=session)
    hypothesis = HypothesisSpec(
        title="Negative news-sentiment reversal",
        economic_rationale=(
            "Company-level news sentiment can temporarily overreact, so equities "
            "with unusually negative sentiment may subsequently mean revert after "
            "industry neutralization."
        ),
        expected_direction="negative",
        research_domains=["news_sentiment"],
        mechanisms=["mean_reversion"],
        catalysts=["news_event"],
        data_concepts=["company news sentiment", "sentiment polarity"],
        preferred_categories=["news"],
        horizon_days=20,
        expected_turnover="high",
        settings_recommendation=SettingsRecommendation(
            baseline=config,
            rationale=(
                "Industry neutralization is the fixed smoke-test baseline and "
                "matches the company-specific news-reversal mechanism."
            ),
            evidence_summary=(
                "No comparable stored setting evidence is available for this "
                "historical smoke test."
            ),
            evidence_label="insufficient",
        ),
        falsification_conditions=[
            "Sharpe is below the configured research threshold",
            "fitness is below the configured research threshold",
            "turnover is outside policy",
            "a required BRAIN test fails",
        ],
        novelty_statement=(
            "This is the first canonical news-sentiment reversal smoke test in "
            "the research-memory taxonomy."
        ),
        candidate_budget=1,
    )
    candidate = AlphaCandidate(
        hypothesis_id=hypothesis.id,
        name="Negative news sentiment reversal smoke test",
        rationale=(
            "Tests whether unusually negative aggregate equity-news sentiment "
            "subsequently mean reverts."
        ),
        expression=operator(
            "rank",
            operator(
                "reverse",
                operator(
                    "ts_zscore",
                    operator("vec_avg", field("nws18_qep")),
                    literal(20),
                ),
            ),
        ),
        settings=config,
        settings_role="baseline",
        settings_rationale=(
            "Uses the declared smoke-test baseline without a settings sweep."
        ),
    )
    proposal = ResearchProposal(
        hypothesis=hypothesis,
        candidates=[candidate],
    )
    orchestrator = AlphaResearchOrchestrator(
        catalog=catalog,
        repository=repository_from_env(),
        config=config,
        policy=SimulationPolicy.from_env(max_candidates_per_run=1),
    )
    report = orchestrator.execute_proposal(
        "Test whether unusually negative company news sentiment mean reverts",
        proposal,
        simulate=True,
    )
    if not report.simulations:
        raise RuntimeError("BRAIN returned no simulation outcome")

    outcome = report.simulations[0]
    decision = report.evaluations[0]
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(
        json.dumps(report.model_dump(mode="json"), indent=2),
        encoding="utf-8",
    )

    print(f"Alpha ID: {outcome.alpha_id}")
    print(f"Expression: {outcome.fastexpr}")
    print(f"Accepted by research gates: {decision.accepted}")
    print(f"Research run: {report.run.id}")
    print(f"Saved: {OUTPUT_PATH.resolve()}")
    return 0 if outcome.success else 1


if __name__ == "__main__":
    raise SystemExit(main())
