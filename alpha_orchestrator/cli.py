"""Command-line entrypoint for catalog search and alpha research runs."""

from __future__ import annotations

import argparse
import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path
from uuid import uuid4

from .catalog import CatalogService
from .env import load_dotenv
from .llm import agent_api_key_available
from .manager import AlphaResearchOrchestrator
from .models import (
    BrainConfig,
    CampaignPolicy,
    CampaignReport,
    CampaignStatus,
    ResearchCampaign,
    ResearchProposal,
    ResearchReport,
    ResearchRun,
    RunStatus,
    SimulationPolicy,
)
from .progress import ResearchProgressNotifier
from .repository import repository_from_env


STRUCTURAL_DEFAULTS = {
    "instrument_type": "EQUITY",
    "region": "USA",
    "universe": "TOP3000",
    "delay": 1,
}


def _locked_context_fields(args: argparse.Namespace) -> tuple[str, ...]:
    """Structural settings the user passed explicitly on the command line."""

    return tuple(
        name
        for name in STRUCTURAL_DEFAULTS
        if getattr(args, name, None) is not None
    )


def _structural(args: argparse.Namespace, name: str):
    value = getattr(args, name, None)
    return STRUCTURAL_DEFAULTS[name] if value is None else value


def _config(args: argparse.Namespace) -> BrainConfig:
    return BrainConfig(
        instrument_type=_structural(args, "instrument_type"),
        region=_structural(args, "region"),
        universe=_structural(args, "universe"),
        delay=_structural(args, "delay"),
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
    # Structural settings default to EQUITY/USA/TOP3000/delay 1. Passing any
    # of them explicitly locks it: the planner may not change it.
    parser.add_argument(
        "--instrument-type",
        type=str.upper,
        help="lock the instrument type (default EQUITY); see `regions`",
    )
    parser.add_argument(
        "--region",
        type=str.upper,
        help="lock the region, e.g. USA, CHN, EUR, ASI, GLB; see `regions`",
    )
    parser.add_argument(
        "--universe",
        type=str.upper,
        help="lock the universe (default TOP3000); see `regions`",
    )
    parser.add_argument(
        "--delay",
        type=int,
        choices=(0, 1),
        help="lock the delay (default 1)",
    )
    parser.add_argument("--decay", type=int, default=0)
    parser.add_argument("--neutralization", default="INDUSTRY")
    parser.add_argument("--truncation", type=float, default=0.08)
    parser.add_argument("--pasteurization", choices=("ON", "OFF"), default="ON")
    parser.add_argument("--test-period", default="P0Y0M0D")
    parser.add_argument("--unit-handling", choices=("VERIFY",), default="VERIFY")
    parser.add_argument("--nan-handling", choices=("ON", "OFF"), default="OFF")
    parser.add_argument("--max-trade", choices=("ON", "OFF"), default="OFF")


# Utility commands that wrap the standalone helper scripts. Their own parsers
# own the options, so everything after the command name is forwarded as-is.
# This keeps one entry point for the whole workflow without duplicating flags.
DELEGATED_COMMANDS: dict[str, tuple[str, str]] = {
    "refresh-operators": (
        "generate_operator_reference",
        "fetch the operators enabled for your BRAIN account into "
        "brain_operators_reference.md",
    ),
    "fetch-fields": (
        "dataset_fields",
        "cache one dataset's fields under Fields/ (e.g. fetch-fields news18)",
    ),
    "telegram": (
        "telegram_bot",
        "check or test the Telegram bot (telegram check | send MESSAGE)",
    ),
    "smoke-test": (
        "run_test_simulation",
        "simulate one fixed alpha end to end to prove the pipeline works",
    ),
}


def _run_delegated(command: str, argv: list[str]) -> int:
    import importlib

    module_name, _ = DELEGATED_COMMANDS[command]
    module = importlib.import_module(module_name)
    return module.main(argv)


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Hypothesis-first WorldQuant BRAIN alpha orchestrator",
        epilog=(
            "Typical order: doctor -> refresh-operators -> research --offline "
            "-> research --simulate -> campaign. See README.md."
        ),
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    subparsers.add_parser(
        "doctor",
        help="show which workflow stages this machine can run (no network)",
    )
    subparsers.add_parser(
        "regions",
        help=(
            "list the instrument types, regions, delays and universes your "
            "BRAIN account can simulate (signs in to BRAIN)"
        ),
    )
    volume_parser = subparsers.add_parser(
        "volume",
        help=(
            "high-volume mode: expand templates across fields and keep every "
            "BRAIN slot busy (no LLM; resumable)"
        ),
    )
    _add_config_arguments(volume_parser)
    volume_parser.add_argument(
        "--max-simulations", type=int, required=True,
        help="hard cap on BRAIN simulations, retries included",
    )
    volume_parser.add_argument(
        "--output-dir", type=Path, default=None,
        help="results folder; reuse it to resume (default research_runs/volume/<region>)",
    )
    volume_parser.add_argument(
        "--datasets", nargs="*", default=[],
        help="only use fields from these dataset IDs (fetched if not cached)",
    )
    volume_parser.add_argument(
        "--partner-datasets", nargs="*", default=[],
        help="where {z} fields in templates come from (fetched if not cached)",
    )
    volume_parser.add_argument(
        "--partners", type=int, default=3,
        help="how many {y} fields to pair with each {x} (default 3)",
    )
    volume_parser.add_argument(
        "--templates", type=Path, default=None,
        help="JSON list of templates with {x} field, {d} window, {g} group slots",
    )
    volume_parser.add_argument("--windows", nargs="*", type=int, default=None)
    volume_parser.add_argument("--groups", nargs="*", default=None)
    volume_parser.add_argument(
        "--neutralizations", nargs="*", type=str.upper, default=None,
        help="simulate each expression under each of these",
    )
    volume_parser.add_argument("--decays", nargs="*", type=int, default=None)
    volume_parser.add_argument(
        "--batch-size", type=int, default=10, choices=range(1, 11), metavar="1-10",
        help="alphas per BRAIN request (1 sends each alone, for regions that refuse batches)",
    )
    volume_parser.add_argument("--max-fields", type=int, default=200)
    volume_parser.add_argument(
        "--underutilized-only", action="store_true",
        help="use only fields BRAIN tags underutilized (needs --refresh-fields once)",
    )
    volume_parser.add_argument(
        "--refresh-fields", action="store_true",
        help="re-download every dataset used, to update usage counts and tags",
    )
    volume_parser.add_argument(
        "--max-dataset-users", type=float, default=None,
        help="skip datasets used by more BRAIN users than this (crowded data)",
    )
    volume_parser.add_argument("--min-coverage", type=float, default=0.6)
    volume_parser.add_argument("--seed", type=int, default=0)
    volume_parser.add_argument(
        "--recheck-correlations", action="store_true",
        help="only retry correlation checks that timed out (no simulations)",
    )
    volume_parser.add_argument(
        "--dry-run", action="store_true",
        help="compile and count the queue without signing in to BRAIN",
    )
    for name, (_, help_text) in DELEGATED_COMMANDS.items():
        subparsers.add_parser(name, help=help_text, add_help=False)

    inspect_parser = subparsers.add_parser(
        "inspect-catalog",
        help="show parsed local catalog counts",
    )
    inspect_parser.add_argument("--fields-root", type=Path)

    operators_parser = subparsers.add_parser(
        "operators", help="show what every operator takes and returns"
    )
    operators_parser.add_argument("--output", type=Path)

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

    campaign_parser = subparsers.add_parser(
        "campaign",
        help=(
            "iteratively improve controlled implementations of one hypothesis"
        ),
    )
    campaign_parser.add_argument("idea")
    _add_campaign_arguments(campaign_parser)

    campaign_discover_parser = subparsers.add_parser(
        "campaign-discover",
        help=(
            "discover a hypothesis, then iteratively improve its controlled "
            "implementations"
        ),
    )
    _add_campaign_arguments(campaign_discover_parser)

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


def _add_campaign_arguments(campaign_parser: argparse.ArgumentParser) -> None:
    campaign_parser.add_argument("--simulate", action="store_true")
    campaign_parser.add_argument("--offline", action="store_true")
    campaign_parser.add_argument("--model")
    campaign_parser.add_argument("--batch-size", type=int, default=8)
    campaign_parser.add_argument("--max-rounds", type=int, default=5)
    campaign_parser.add_argument(
        "--max-total-simulations",
        type=int,
        default=40,
    )
    campaign_parser.add_argument(
        "--stop-after-stalled-rounds",
        type=int,
        default=2,
    )
    campaign_parser.add_argument(
        "--confirmation-rounds",
        type=int,
        default=1,
    )
    campaign_parser.add_argument(
        "--minimum-score-improvement",
        type=float,
        default=0.05,
    )
    campaign_parser.add_argument("--fields-root", type=Path)
    campaign_parser.add_argument("--output", type=Path)
    _add_config_arguments(campaign_parser)


def _session(offline: bool):
    if offline:
        return None
    import ace_lib as ace

    return ace.start_session()


def _write_json_report(report, path: Path) -> Path:
    """Atomically write the latest terminal run state."""

    path.parent.mkdir(parents=True, exist_ok=True)
    report.report_generated_at = datetime.now(timezone.utc)
    temporary = path.with_name(f".{path.name}.{uuid4().hex}.tmp")
    try:
        temporary.write_text(
            report.model_dump_json(indent=2),
            encoding="utf-8",
        )
        os.replace(temporary, path)
    finally:
        temporary.unlink(missing_ok=True)
    return path


def _write_report(report: ResearchReport, output: Path | None) -> Path:
    path = output or Path("research_runs") / report.run.id / "report.json"
    return _write_json_report(report, path)


def _write_campaign_report(
    report: CampaignReport,
    output: Path | None,
) -> Path:
    path = (
        output
        or Path("research_runs")
        / "campaigns"
        / report.campaign.id
        / "campaign.json"
    )
    return _write_json_report(report, path)


def _command_idea(args: argparse.Namespace) -> str:
    if args.command in {"discover", "campaign-discover"}:
        return "Autonomous hypothesis discovery"
    return getattr(args, "idea", "Saved research proposal")


def _failed_research_report(
    args: argparse.Namespace,
    error: Exception,
    *,
    phase: str,
) -> ResearchReport:
    now = datetime.now(timezone.utc)
    return ResearchReport(
        run=ResearchRun(
            idea=_command_idea(args),
            model=getattr(args, "model", None),
            status=RunStatus.FAILED,
            error=str(error),
            updated_at=now,
        ),
        failure_phase=phase,
        error_type=type(error).__name__,
        partial=True,
    )


def _failed_campaign_report(
    args: argparse.Namespace,
    error: Exception,
    *,
    phase: str,
) -> CampaignReport:
    now = datetime.now(timezone.utc)
    return CampaignReport(
        campaign=ResearchCampaign(
            idea=_command_idea(args),
            model=getattr(args, "model", None),
            status=CampaignStatus.FAILED,
            batch_size=args.batch_size,
            max_rounds=args.max_rounds,
            max_total_simulations=args.max_total_simulations,
            stop_after_stalled_rounds=args.stop_after_stalled_rounds,
            confirmation_rounds=args.confirmation_rounds,
            stop_reason="campaign execution failed",
            error=str(error),
            updated_at=now,
        ),
        failure_phase=phase,
        error_type=type(error).__name__,
        partial=True,
    )


def _ensure_failed_research_report(
    report: ResearchReport,
    error: Exception,
    *,
    phase: str,
) -> ResearchReport:
    report.run.status = RunStatus.FAILED
    report.run.error = str(error)
    report.run.updated_at = datetime.now(timezone.utc)
    report.failure_phase = report.failure_phase or phase
    report.error_type = report.error_type or type(error).__name__
    report.partial = True
    return report


def _run_volume(args: argparse.Namespace) -> int:
    from .catalog import CatalogService
    from .fastexpr import FastExprCompiler
    from .volume import DEFAULT_GROUPS, DEFAULT_TEMPLATES, DEFAULT_WINDOWS, VolumeRunner, VolumeSettings

    config = _config(args)
    templates = list(DEFAULT_TEMPLATES)
    if args.templates:
        templates = json.loads(args.templates.read_text(encoding="utf-8"))
    settings = VolumeSettings(
        config=config,
        templates=templates,
        windows=args.windows or list(DEFAULT_WINDOWS),
        groups=args.groups or list(DEFAULT_GROUPS),
        neutralizations=args.neutralizations or [],
        decays=args.decays or [],
        dataset_ids=args.datasets,
        partner_dataset_ids=args.partner_datasets,
        partners_per_field=args.partners,
        max_simulations=args.max_simulations,
        max_fields=args.max_fields,
        min_coverage=args.min_coverage,
        seed=args.seed,
        max_dataset_users=args.max_dataset_users,
        underutilized_only=args.underutilized_only,
    )
    output_dir = args.output_dir or Path("research_runs") / "volume" / (
        f"{config.region.lower()}_{config.universe.lower()}_d{config.delay}"
    )
    catalog = CatalogService()
    # A dry run stays offline unless a refresh was asked for.
    if not args.dry_run or args.refresh_fields:
        catalog.session = _session(False)
        wanted = set(args.datasets) | set(args.partner_datasets)
        if args.refresh_fields and not wanted:
            wanted = {
                item.dataset_id
                for item in catalog.fields
                if (item.instrument_type, item.region, item.universe, item.delay)
                == (config.instrument_type, config.region, config.universe, config.delay)
            }
        for dataset_id in sorted(wanted):
            catalog.ensure_dataset_fields(
                dataset_id, config, force=args.refresh_fields
            )
    policy = SimulationPolicy.from_env()
    if args.batch_size != policy.max_multi_simulation_size:
        policy = SimulationPolicy.model_construct(
            **{**policy.model_dump(), "max_multi_simulation_size": args.batch_size}
        )
    compiler = FastExprCompiler(
        operators=catalog.operators, fields=catalog.fields, policy=policy
    )
    runner = VolumeRunner(
        session=catalog.session,
        compiler=compiler,
        fields=catalog.fields,
        settings=settings,
        output_dir=output_dir,
        policy=policy,
        dataset_users={
            dataset.id: dataset.user_count or 0 for dataset in catalog.datasets
        },
    )
    if not runner.fields:
        print(
            "No fields match. With --underutilized-only, run once with "
            "--refresh-fields so the cached fields carry BRAIN's tag."
        )
        return 1
    if args.dry_run:
        valid = 0
        for text, variant in runner.queue(set()):
            if runner._compile(text, variant) is not None:
                valid += 1
        print(f"Fields: {len(runner.fields)}; templates: {len(templates)}")
        print(f"Expressions that compile: {valid}")
        return 0
    if args.recheck_correlations:
        print(json.dumps(runner.recheck_pending_correlations(), indent=2))
        return 0
    summary = runner.run()
    print(json.dumps({k: summary[k] for k in (
        "simulations_used", "with_metrics", "passing", "compile_skipped_this_run"
    )}, indent=2))
    print(f"Summary: {runner.summary_path.resolve()}")
    return 0


def main(argv: list[str] | None = None) -> int:
    env_loaded = load_dotenv()
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] in DELEGATED_COMMANDS:
        return _run_delegated(argv[0], argv[1:])
    args = _build_parser().parse_args(argv)

    if args.command == "regions":
        import ace_lib as ace

        session = ace.start_session()
        frame = ace.get_instrument_type_region_delay(
            session,
            settings_options=ace.get_simulation_setting_schema(session),
        )
        if frame.empty:
            print("BRAIN returned no simulation contexts for this account.")
            return 1
        print("Pass these to research, discover, campaign or campaign-discover,")
        print("for example: --region CHN --universe TOP2000U --delay 1\n")
        for _, row in frame.sort_values(
            ["InstrumentType", "Region", "Delay"]
        ).iterrows():
            universes = ", ".join(str(value) for value in row["Universe"])
            print(
                f"{row['InstrumentType']:<8} {row['Region']:<5} "
                f"delay {row['Delay']}  universes: {universes}"
            )
        return 0

    if args.command == "doctor":
        from .doctor import render, run_checks

        doctor_catalog = CatalogService()
        print(
            render(
                run_checks(
                    env_loaded=env_loaded,
                    count_operators=lambda: len(doctor_catalog.operators),
                    count_fields=lambda: len(doctor_catalog.fields),
                )
            )
        )
        return 0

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

    if args.command == "operators":
        from .operator_spec import render_operator_table

        table = render_operator_table(catalog.operators)
        if args.output:
            args.output.write_text(table, encoding="utf-8")
            print(f"Wrote {args.output}")
        else:
            print(table)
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

    if args.command == "volume":
        return _run_volume(args)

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

    if (
        args.command in {
            "research",
            "discover",
            "campaign",
            "campaign-discover",
        }
        and not agent_api_key_available()
    ):
        error = RuntimeError(
            "ALPHA_AGENT_API_KEY or OPENAI_API_KEY is required for "
            "manager-agent planning"
        )
        if args.command in {"campaign", "campaign-discover"}:
            failure_report = _failed_campaign_report(
                args,
                error,
                phase="preflight",
            )
            failure_path = _write_campaign_report(
                failure_report,
                args.output,
            )
        else:
            failure_report = _failed_research_report(
                args,
                error,
                phase="preflight",
            )
            failure_path = _write_report(failure_report, args.output)
        print(f"Research run failed: {error}")
        print(f"Report: {failure_path.resolve()}")
        return 1

    orchestrator: AlphaResearchOrchestrator | None = None
    try:
        config = _config(args)
        catalog.session = _session(args.offline)
        orchestrator = AlphaResearchOrchestrator(
            catalog=catalog,
            repository=repository_from_env(),
            config=config,
            policy=SimulationPolicy.from_env(
                max_candidates_per_run=getattr(
                    args,
                    "max_candidates",
                    getattr(args, "batch_size", 8),
                )
            ),
            model=getattr(args, "model", None),
            locked_context_fields=_locked_context_fields(args),
        )
        if args.command == "research":
            report = orchestrator.plan_and_run(args.idea, simulate=args.simulate)
        elif args.command == "discover":
            report = orchestrator.discover_and_run(simulate=args.simulate)
        elif args.command in {"campaign", "campaign-discover"}:
            campaign_policy = CampaignPolicy(
                batch_size=args.batch_size,
                max_rounds=args.max_rounds,
                max_total_simulations=args.max_total_simulations,
                stop_after_stalled_rounds=args.stop_after_stalled_rounds,
                confirmation_rounds=args.confirmation_rounds,
                minimum_score_improvement=args.minimum_score_improvement,
            )
            if args.command == "campaign-discover":
                campaign_report = orchestrator.discover_campaign(
                    simulate=args.simulate,
                    campaign_policy=campaign_policy,
                )
            else:
                campaign_report = orchestrator.run_campaign(
                    args.idea,
                    simulate=args.simulate,
                    campaign_policy=campaign_policy,
                )
            campaign_path = _write_campaign_report(
                campaign_report,
                args.output,
            )
            print(f"Campaign status: {campaign_report.campaign.status}")
            print(
                "Rounds completed: "
                f"{campaign_report.campaign.rounds_completed}"
            )
            print(
                "Current iteration: "
                f"{campaign_report.current_iteration}"
            )
            print(
                "Simulations: "
                f"{campaign_report.campaign.simulations_used}"
            )
            print(
                "Planning rounds skipped: "
                f"{len(campaign_report.planning_failures)}"
            )
            print(
                "Best candidate: "
                f"{campaign_report.campaign.best_candidate_id or 'none'}"
            )
            print(
                "Stop reason: "
                f"{campaign_report.campaign.stop_reason or 'none'}"
            )
            print(f"Report: {campaign_path.resolve()}")
            return 0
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
        if args.command in {"campaign", "campaign-discover"}:
            failure_report = (
                orchestrator.last_campaign_report
                if orchestrator is not None
                else None
            )
            if failure_report is None:
                failure_report = _failed_campaign_report(
                    args,
                    exc,
                    phase="setup",
                )
            else:
                failure_report.campaign.status = CampaignStatus.FAILED
                failure_report.campaign.error = str(exc)
                failure_report.campaign.updated_at = datetime.now(timezone.utc)
                failure_report.campaign.stop_reason = (
                    failure_report.campaign.stop_reason
                    or "campaign execution failed"
                )
                failure_report.failure_phase = (
                    failure_report.failure_phase or "campaign"
                )
                failure_report.error_type = (
                    failure_report.error_type or type(exc).__name__
                )
                failure_report.partial = True
            failure_path = _write_campaign_report(
                failure_report,
                args.output,
            )
        else:
            failure_report = (
                orchestrator.last_report
                if orchestrator is not None
                else None
            )
            if failure_report is None:
                failure_report = _failed_research_report(
                    args,
                    exc,
                    phase="setup",
                )
            else:
                failure_report = _ensure_failed_research_report(
                    failure_report,
                    exc,
                    phase="execution",
                )
            failure_path = _write_report(failure_report, args.output)
        print(f"Research run failed: {exc}")
        print(f"Report: {failure_path.resolve()}")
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
