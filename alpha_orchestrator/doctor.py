"""Offline readiness check for the alpha research workflow.

``doctor`` answers one question before any money or time is spent: which
stages of the workflow can this machine run right now?  It never contacts
BRAIN, the model provider, Telegram, or Supabase, and it never prints a secret
value; it only reports whether each setting is present.
"""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path
from typing import Callable

PLACEHOLDER_PREFIXES = ("replace_with", "your-", "https://your-project")


@dataclass(frozen=True)
class Check:
    name: str
    ok: bool
    detail: str
    needed_for: str


def _configured(*names: str) -> bool:
    for name in names:
        value = os.environ.get(name, "").strip()
        if value and not value.lower().startswith(PLACEHOLDER_PREFIXES):
            return True
    return False


def _session_file() -> Path:
    configured = os.environ.get("BRAIN_SESSION_FILE", "").strip()
    if configured and not configured.startswith("/absolute/private/path"):
        return Path(configured).expanduser()
    return Path.home() / "secrets" / "platform-brain-session.json"


def _credentials_file() -> Path:
    return Path.home() / "secrets" / "platform-brain.json"


def run_checks(
    *,
    env_loaded: bool,
    count_operators: Callable[[], int],
    count_fields: Callable[[], int],
) -> list[Check]:
    checks: list[Check] = [
        Check(
            ".env file",
            env_loaded,
            "loaded" if env_loaded else "not found; copy .env.example to .env",
            "everything (settings can also come from the shell)",
        )
    ]

    try:
        operators = count_operators()
    except Exception as exc:  # pragma: no cover - defensive
        operators = 0
        operator_detail = f"could not parse: {exc}"
    else:
        operator_detail = f"{operators} operators in brain_operators_reference.md"
    checks.append(
        Check(
            "Operator catalog",
            operators > 0,
            operator_detail
            if operators
            else "missing; run `refresh-operators` once while signed in to BRAIN",
            "planning",
        )
    )

    try:
        fields = count_fields()
    except Exception as exc:  # pragma: no cover - defensive
        fields = 0
        field_detail = f"could not parse: {exc}"
    else:
        field_detail = f"{fields} cached fields"
    checks.append(
        Check(
            "Field cache",
            fields > 0,
            field_detail
            if fields
            else "empty; run `fetch-fields <dataset>` or plan without --offline",
            "offline planning",
        )
    )

    model = (
        os.environ.get("ALPHA_AGENT_MODEL")
        or os.environ.get("OPENAI_MODEL")
        or "gpt-5-mini (default)"
    )
    checks.append(
        Check(
            "Planner model key",
            _configured("ALPHA_AGENT_API_KEY", "OPENAI_API_KEY"),
            f"model {model}",
            "research, discover, campaign",
        )
    )

    has_credentials = _configured(
        "BRAIN_CREDENTIAL_EMAIL"
    ) and _configured("BRAIN_CREDENTIAL_PASSWORD")
    has_credentials = has_credentials or _credentials_file().is_file()
    session_file = _session_file()
    session_detail = (
        "saved session found" if session_file.is_file() else "no saved session yet"
    )
    checks.append(
        Check(
            "BRAIN sign-in",
            has_credentials or session_file.is_file(),
            (
                "credentials configured, " if has_credentials else
                "no stored credentials (you will be prompted), "
            )
            + session_detail,
            "live catalog lookups and --simulate",
        )
    )

    checks.append(
        Check(
            "Telegram",
            _configured("TELEGRAM_BOT_TOKEN") and _configured("TELEGRAM_CHAT_ID"),
            "Persona links and progress go to Telegram"
            if _configured("TELEGRAM_BOT_TOKEN")
            else "not set; Persona links are printed in the terminal",
            "unattended sign-in and progress messages (optional)",
        )
    )

    supabase = _configured("SUPABASE_URL") and _configured(
        "SUPABASE_SERVICE_ROLE_KEY", "SUPABASE_KEY"
    )
    checks.append(
        Check(
            "Supabase",
            supabase,
            "results, memory and scorecards stored in Supabase"
            if supabase
            else "not set; results go to research_runs/events.jsonl only",
            "memory-search, scorecards, progress (optional)",
        )
    )
    return checks


def readiness(checks: list[Check]) -> list[tuple[str, bool]]:
    by_name = {check.name: check.ok for check in checks}
    plan = by_name["Planner model key"] and by_name["Operator catalog"]
    return [
        ("Plan offline (research/discover --offline)", plan and by_name["Field cache"]),
        # BRAIN can always prompt for a login interactively, so a missing
        # stored credential only matters for unattended runs.
        ("Plan with live catalog (research/discover)", plan),
        ("Simulate on BRAIN (--simulate, campaign)", plan),
        (
            "Simulate rounds written outside the program "
            "(campaign --planner handoff)",
            by_name["Operator catalog"] and by_name["Field cache"],
        ),
        ("Cross-run memory and scorecards", by_name["Supabase"]),
    ]


def render(checks: list[Check]) -> str:
    lines = ["Setup", ""]
    for check in checks:
        mark = "ok " if check.ok else "-- "
        lines.append(f"  [{mark}] {check.name}: {check.detail}")
        lines.append(f"         needed for {check.needed_for}")
    lines += ["", "What you can run now", ""]
    for label, ok in readiness(checks):
        lines.append(f"  [{'yes' if ok else 'no '}] {label}")
    return "\n".join(lines)
