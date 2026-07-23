"""Command-line entrypoint for catalog search and alpha research runs."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from .catalog import CatalogService
from .env import load_dotenv
from .llm import agent_api_key_available
from .manager import AlphaResearchOrchestrator
from .models import BrainConfig, ResearchProposal, SimulationPolicy
from .progress import ResearchProgressNotifier
from .repository import repository_from_env


def _config(args: argparse.Namespace) -> BrainConfig:
    return BrainConfig(
        instrument_type=args.instrument_type,
        region=args.region,
        universe=args.universe,
        delay=args.delay,
        decay=args.decay,
        neutralization=args.neutralization,
        truncation=args.truncation,
        pasteurization=args.pasteurization,
        test_period=args.test_period,
        unit_handling=args.unit_handling,
        nan_handling=args.nan_handling,
        max_trade=args.max_trade,
    )


def _add_config_arguments(parser: argparse.ArgumentParser) -> None:
    parser.add_argument("--instrument-type", default="EQUITY")
    parser.add_argument("--region", default="USA")
    parser.add_argument("--universe", default="TOP3000")
    parser.add_argument("--delay", type=int, choices=(0, 1), default=1)
    parser.add_argument("--decay", type=int, default=0)
    parser.add_argument("--neutralization", default="INDUSTRY")
    parser.add_argument("--truncation", type=float, default=0.08)
    parser.add_argument("--pasteurization", choices=("ON", "OFF"), default="ON")
    parser.add_argument("--test-period", default="P0Y0M0D")
    parser.add_argument("--unit-handling", choices=("VERIFY",), default="VERIFY")
    parser.add_argument("--nan-handling", choices=("ON", "OFF"), default="OFF")
    parser.add_argument("--max-trade", choices=("ON", "OFF"), default="OFF")


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Hypothesis-first WorldQuant BRAIN alpha orchestrator"
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    inspect_parser = subparsers.add_parser(
        "inspect-catalog",
        help="show parsed local catalog counts",
    )
    inspect_parser.add_argument("--fields-root", type=Path)

    search_parser = subparsers.add_parser("search", help="search a local catalog")
    search_parser.add_argument("kind", choices=("datasets", "fields", "operators"))
    search_parser.add_argument("query")
    search_parser.add_argument("--limit", type=int, default=10)
    search_parser.add_argument("--fields-root", type=Path)
    _add_config_arguments(search_parser)

    research_parser = subparsers.add_parser(
        "research",
        help="ask the manager agent to create and optionally simulate candidates",
    )
    research_parser.add_argument("idea")
    research_parser.add_argument("--simulate", action="store_true")
    research_parser.add_argument("--offline", action="store_true")
    research_parser.add_argument("--model")
    research_parser.add_argument("--max-candidates", type=int, default=8)
    research_parser.add_argument("--fields-root", type=Path)
    research_parser.add_argument("--output", type=Path)
    _add_config_arguments(research_parser)

    discover_parser = subparsers.add_parser(
        "discover",
        help=(
            "let the manager originate a research statement and optionally "
            "simulate its candidates"
        ),
    )
    discover_parser.add_argument("--simulate", action="store_true")
    discover_parser.add_argument("--offline", action="store_true")
    discover_parser.add_argument("--model")
    discover_parser.add_argument("--max-candidates", type=int, default=8)
    discover_parser.add_argument("--fields-root", type=Path)
    discover_parser.add_argument("--output", type=Path)
    _add_config_arguments(discover_parser)

    execute_parser = subparsers.add_parser(
        "execute",
        help="validate and optionally simulate a saved ResearchProposal JSON",
    )
    execute_parser.add_argument("proposal", type=Path)
    execute_parser.add_argument("--idea", default="Saved research proposal")
    execute_parser.add_argument("--simulate", action="store_true")
    execute_parser.add_argument("--offline", action="store_true")
    execute_parser.add_argument("--fields-root", type=Path)
    execute_parser.add_argument("--output", type=Path)
    _add_config_arguments(execute_parser)

    memory_parser = subparsers.add_parser(
        "memory-search",
        help="search prior hypotheses and outcomes in Supabase research memory",
    )
    memory_parser.add_argument("query")
    memory_parser.add_argument("--limit", type=int, default=10)
    memory_parser.add_argument("--research-domain")
    memory_parser.add_argument("--mechanism")
    _add_config_arguments(memory_parser)

    embedding_parser = subparsers.add_parser(
        "embeddings-backfill",
        help="generate missing research-memory embeddings with Supabase AI",
    )
    embedding_parser.add_argument(
        "--force",
        action="store_true",
        help="regenerate rows that already use the current embedding model",
    )

    scorecard_parser = subparsers.add_parser(
        "area-scorecards",
        help="compare research-area viability, evidence, and crowding",
    )
    scorecard_parser.add_argument(
        "--dimension",
        choices=("asset_class", "research_domain", "mechanism", "catalyst"),
        default="research_domain",
    )
    scorecard_parser.add_argument("--limit", type=int, default=20)
    _add_config_arguments(scorecard_parser)

    setting_scorecard_parser = subparsers.add_parser(
        "settings-scorecards",
        help="compare evidence for simulation settings within a research context",
    )
    setting_scorecard_parser.add_argument(
        "--context-dimension",
        choices=("asset_class", "research_domain", "mechanism", "catalyst"),
        default="research_domain",
    )
    setting_scorecard_parser.add_argument("--context-term")
    setting_scorecard_parser.add_argument(
        "--setting-dimension",
        choices=(
            "neutralization",
            "decay",
            "truncation",
            "pasteurization",
            "test_period",
            "nan_handling",
            "max_trade",
        ),
        default="neutralization",
    )
    setting_scorecard_parser.add_argument("--limit", type=int, default=30)
    _add_config_arguments(setting_scorecard_parser)

    progress_parser = subparsers.add_parser(
        "progress",
        help="show permanent simulation/alpha counters",
    )
    progress_parser.add_argument(
        "--notify",
        action="store_true",
        help="send the current counters to Telegram immediately",
    )
    return parser


def _session(offline: bool):
    if offline:
        return None
    import ace_lib as ace

    return ace.start_session()


def _write_report(report, output: Path | None) -> Path:
    path = output or Path("research_runs") / report.run.id / "report.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(report.model_dump_json(indent=2), encoding="utf-8")
    return path


def main() -> int:
    load_dotenv()
    args = _build_parser().parse_args()
    catalog = CatalogService(
        fields_root=args.fields_root if hasattr(args, "fields_root") else None,
    )

    if args.command == "inspect-catalog":
        print(
            json.dumps(
                {
                    "operators": len(catalog.operators),
                    "datasets": len(catalog.datasets),
                    "fields": len(catalog.fields),
                    "fields_root": str(catalog.fields_root),
                },
                indent=2,
            )
        )
        return 0

    if args.command == "search":
        config = _config(args)
        if args.kind == "datasets":
            results = catalog.search_datasets(args.query, limit=args.limit)
        elif args.kind == "fields":
            results = catalog.search_fields(
                args.query,
                config=config,
                limit=args.limit,
            )
        else:
            results = catalog.search_operators(
                args.query,
                limit=args.limit,
            )
        print(json.dumps([item.model_dump(mode="json") for item in results], indent=2))
        return 0

    if args.command == "memory-search":
        repository = repository_from_env()
        results = repository.search_research_memory(
            args.query,
            config=_config(args),
            limit=args.limit,
            research_domain=args.research_domain,
            mechanism=args.mechanism,
        )
        print(json.dumps(results, indent=2))
        return 0

    if args.command == "embeddings-backfill":
        repository = repository_from_env()
        backfill = getattr(
            repository,
            "backfill_research_memory_embeddings",
            None,
        )
        if backfill is None:
            print("Embedding backfill requires the Supabase repository")
            return 1
        print(json.dumps(backfill(force=args.force), indent=2))
        return 0

    if args.command == "area-scorecards":
        repository = repository_from_env()
        results = repository.get_research_area_scorecards(
            dimension=args.dimension,
            region=args.region,
            limit=args.limit,
        )
        print(json.dumps(results, indent=2))
        return 0

    if args.command == "settings-scorecards":
        repository = repository_from_env()
        results = repository.get_simulation_setting_scorecards(
            context_dimension=args.context_dimension,
            context_term=args.context_term,
            setting_dimension=args.setting_dimension,
            region=args.region,
            limit=args.limit,
        )
        print(json.dumps(results, indent=2))
        return 0

    if args.command == "progress":
        repository = repository_from_env()
        counters = repository.get_generation_counters()
        output = counters.model_dump(mode="json")
        if args.notify:
            output["telegram_sent"] = ResearchProgressNotifier.from_env(
                repository
            ).maybe_notify(force=True)
        print(json.dumps(output, indent=2))
        return 0

    config = _config(args)
    if args.command in {"research", "discover"} and not agent_api_key_available():
        print(
            "Research run failed: ALPHA_AGENT_API_KEY or OPENAI_API_KEY "
            "is required for manager-agent planning"
        )
        return 1
    catalog.session = _session(args.offline)
    orchestrator = AlphaResearchOrchestrator(
        catalog=catalog,
        repository=repository_from_env(),
        config=config,
        policy=SimulationPolicy(
            max_candidates_per_run=getattr(args, "max_candidates", 8)
        ),
        model=getattr(args, "model", None),
    )
    try:
        if args.command == "research":
            report = orchestrator.plan_and_run(args.idea, simulate=args.simulate)
        elif args.command == "discover":
            report = orchestrator.discover_and_run(simulate=args.simulate)
        else:
            proposal = ResearchProposal.model_validate_json(
                args.proposal.read_text(encoding="utf-8")
            )
            report = orchestrator.execute_proposal(
                args.idea,
                proposal,
                simulate=args.simulate,
            )
    except Exception as exc:
        print(f"Research run failed: {exc}")
        return 1

    report_path = _write_report(report, args.output)
    print(f"Run status: {report.run.status}")
    print(f"Compiled candidates: {len(report.compiled)}")
    print(f"Simulations: {len(report.simulations)}")
    print(f"Accepted: {sum(item.accepted for item in report.evaluations)}")
    print(f"Report: {report_path.resolve()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
