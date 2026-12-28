"""Handoff planner: rounds written outside the program instead of by its LLM.

With ``--planner handoff`` a campaign never calls a model provider. Somebody
else (Claude in the project chat, or a person) writes each round as a small
JSON file. The program checks it, simulates it, writes a brief with the
measured results, and stops. The next round starts when a new file is there.

This module holds the file format and the brief. Compilation, simulation,
evaluation, stop rules and storage are the same code the automatic planner
uses, so results from both modes are comparable.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from .campaign_feedback import (
    cost_sensitive_region_note,
    direction_warning,
    refinement_parents,
    result_rows,
)
from .fastexpr import ExpressionValidationError, FastExprCompiler
from .manager import campaign_candidate_score, root_hypothesis_of
from .models import (
    BrainConfig,
    CampaignReport,
    HypothesisSpec,
    ResearchProposal,
    TUNABLE_SETTING_FIELDS,
)
from .volume import parse_expression

DEFAULT_AUTHOR = "handoff"

_ROUND_KEYS = {"author", "hypothesis", "settings", "alternatives", "candidates"}
_SETTINGS_TEXT = {"rationale", "evidence_summary", "evidence_label"}
_CANDIDATE_KEYS = {
    "name",
    "expression",
    "rationale",
    "settings",
    "parent",
    "variation_type",
    "variation_rationale",
}


class HandoffError(ValueError):
    """A written round cannot be used as it stands."""


def round_path(folder: Path, iteration: int) -> Path:
    return folder / f"round-{iteration}.json"


def brief_path(folder: Path, iteration: int) -> Path:
    return folder / f"round-{iteration}-brief.md"


def _reject_unknown(name: str, value: Any, allowed: set[str]) -> dict[str, Any]:
    if not isinstance(value, dict):
        raise HandoffError(f"{name} must be a JSON object")
    unknown = sorted(set(value) - allowed)
    if unknown:
        raise HandoffError(
            f"{name} has unknown keys {', '.join(unknown)}; "
            f"allowed: {', '.join(sorted(allowed))}"
        )
    return value


def _candidate_ids(report: CampaignReport | None) -> dict[str, str]:
    """Earlier candidates by ID and by name; the latest round wins a name."""

    known: dict[str, str] = {}
    for item in report.rounds if report else []:
        for compiled in item.compiled:
            known[compiled.candidate.name] = compiled.candidate.id
            known[compiled.candidate.id] = compiled.candidate.id
    return known


def load_round(
    path: Path,
    *,
    config: BrainConfig,
    compiler: FastExprCompiler,
    report: CampaignReport | None = None,
) -> tuple[ResearchProposal, str]:
    """Read a written round and return the proposal with its author's name.

    Accepts the compact format described in docs/HANDOFF.md, or a full
    ``ResearchProposal`` as saved in run reports.
    """

    try:
        payload = json.loads(path.read_text(encoding="utf-8-sig"))
    except json.JSONDecodeError as exc:
        raise HandoffError(f"{path} is not valid JSON: {exc}") from exc
    if not isinstance(payload, dict):
        raise HandoffError(f"{path} must hold one JSON object")

    hypothesis = payload.get("hypothesis")
    if isinstance(hypothesis, dict) and "settings_recommendation" in hypothesis:
        author = str(payload.get("author") or DEFAULT_AUTHOR)
        return ResearchProposal.model_validate(payload), author

    _reject_unknown("the round", payload, _ROUND_KEYS)
    author = str(payload.get("author") or DEFAULT_AUTHOR)
    root = root_hypothesis_of(report)
    if hypothesis is None:
        if root is None:
            raise HandoffError("the first round needs a hypothesis")
        hypothesis = root.model_dump(
            mode="json",
            exclude={"id", "settings_recommendation", "candidate_budget"},
        )
        start = root.settings_recommendation.baseline
    else:
        _reject_unknown(
            "hypothesis",
            hypothesis,
            set(HypothesisSpec.model_fields)
            - {"id", "settings_recommendation", "candidate_budget"},
        )
        start = config

    raw_settings = _reject_unknown(
        "settings",
        payload.get("settings") or {},
        set(BrainConfig.model_fields) | _SETTINGS_TEXT,
    )

    def with_changes(base: BrainConfig, changes: dict[str, Any]) -> BrainConfig:
        return BrainConfig.model_validate({**base.model_dump(), **changes})

    baseline = with_changes(
        start,
        {k: v for k, v in raw_settings.items() if k not in _SETTINGS_TEXT},
    )
    alternatives = [
        with_changes(
            baseline,
            _reject_unknown("an alternative", item, set(TUNABLE_SETTING_FIELDS)),
        )
        for item in payload.get("alternatives") or []
    ]
    rationale = raw_settings.get("rationale") or (
        "Baseline settings chosen by the author of this written round."
    )

    raw_candidates = payload.get("candidates")
    if not isinstance(raw_candidates, list) or not raw_candidates:
        raise HandoffError("the round needs a non-empty list of candidates")
    known = _candidate_ids(report)
    candidates = []
    problems = []
    for index, raw in enumerate(raw_candidates, start=1):
        item = _reject_unknown(f"candidate {index}", raw, _CANDIDATE_KEYS)
        label = str(item.get("name") or f"candidate {index}")
        missing = [
            key for key in ("name", "expression", "rationale") if not item.get(key)
        ]
        if missing:
            problems.append(f"{label}: missing {', '.join(missing)}")
            continue
        changes = _reject_unknown(
            f"{label} settings", item.get("settings") or {}, set(TUNABLE_SETTING_FIELDS)
        )
        parent = item.get("parent")
        if parent and str(parent) not in known:
            problems.append(f"{label}: unknown parent {parent!r}")
            continue
        try:
            expression = parse_expression(str(item["expression"]), compiler)
        except ExpressionValidationError as exc:
            problems.append(f"{label}: {exc}")
            continue
        settings = with_changes(baseline, changes)
        candidate = {
            "name": label,
            "rationale": item["rationale"],
            "expression": expression.model_dump(),
            "settings": settings.model_dump(),
            "settings_role": "baseline" if settings == baseline else "alternative",
            "settings_rationale": rationale,
            "parent_candidate_id": known.get(str(parent)) if parent else None,
        }
        for key in ("variation_type", "variation_rationale"):
            if item.get(key):
                candidate[key] = item[key]
        candidates.append(candidate)
    if problems:
        raise HandoffError("; ".join(problems))

    proposal = ResearchProposal.model_validate(
        {
            "hypothesis": {
                **hypothesis,
                "candidate_budget": len(candidates),
                "settings_recommendation": {
                    "baseline": baseline.model_dump(),
                    "rationale": rationale,
                    "evidence_summary": raw_settings.get("evidence_summary")
                    or "No settings evidence was recorded for this written round.",
                    "evidence_label": raw_settings.get("evidence_label")
                    or "insufficient",
                    "alternatives": [item.model_dump() for item in alternatives],
                },
            },
            "candidates": candidates,
        }
    )
    return proposal, author


def _cell(value: Any) -> str:
    if value is None or value == "" or value == []:
        return "-"
    if isinstance(value, list):
        value = ", ".join(str(item) for item in value)
    return str(value).replace("|", "\\|").replace("\n", " ")


def render_brief(
    report: CampaignReport,
    *,
    iteration: int,
    batch_size: int,
    folder: Path,
) -> str:
    """What the author of the next round needs to know, as Markdown."""

    campaign = report.campaign
    root = root_hypothesis_of(report)
    target = round_path(folder, iteration)
    saved = campaign.id if folder.name == campaign.id else f'"{folder}"'
    lines = [
        f"# Round {iteration}: {campaign.idea}",
        "",
        f"Write up to {batch_size} candidates to `{target.name}` in this "
        f"folder, then run:",
        "",
        f"    python run_alpha_research.py campaign --resume {saved} --simulate",
        "",
        "The file format is in docs/HANDOFF.md. Leave out `--simulate` to "
        "check the file without simulating.",
        "",
        f"- Simulations used: {campaign.simulations_used} of "
        f"{campaign.max_total_simulations}",
        f"- Rounds done: {campaign.rounds_completed} of {campaign.max_rounds}",
        f"- Rounds in a row without improvement: {campaign.stalled_rounds} "
        f"(stops at {campaign.stop_after_stalled_rounds})",
    ]
    if root is None:
        lines += ["", "No round has run yet, so this file also sets the hypothesis."]
        return "\n".join(lines) + "\n"

    lines += [
        "",
        "## Hypothesis (fixed for this campaign)",
        "",
        root.economic_rationale,
        "",
        f"- Expected direction: {root.expected_direction}",
        f"- Horizon: {root.horizon_days} days",
        "- Rejected if: " + "; ".join(root.falsification_conditions),
    ]
    rows = result_rows(report, score=campaign_candidate_score)
    for note in (direction_warning(rows), cost_sensitive_region_note(rows)):
        if note:
            lines += ["", f"**{note}**"]

    names = {
        compiled.candidate.id: compiled.candidate.name
        for item in report.rounds
        for compiled in item.compiled
    }
    lines += [
        "",
        "## Results, best first",
        "",
        "| Name | Round | Sharpe | Risk-neutral Sharpe | Fitness | Turnover "
        "| Holdings | Self corr. | Prod corr. | Failed checks | Yearly Sharpe |",
        "|---|---|---|---|---|---|---|---|---|---|---|",
    ]
    for row in rows:
        values = [
            names.get(row["candidate_id"], row["candidate_id"]),
            row["iteration"],
            row["sharpe"],
            row["risk_neutralized_sharpe"],
            row["fitness"],
            row["turnover"],
            row["holdings"],
            row["self_correlation"],
            row["prod_correlation"],
            row["failed_checks"],
            row["yearly_sharpe"],
        ]
        lines.append("| " + " | ".join(_cell(value) for value in values) + " |")
    if not rows:
        lines.append("| no simulated results yet |" + " |" * 10)

    if rows:
        parents = refinement_parents(rows)
        lines += [
            "",
            "Best to build on: "
            + ", ".join(names.get(p["candidate_id"], "?") for p in parents),
            "",
            "## Expressions and diagnosis",
        ]
    for row in rows:
        settings = row["settings"] or {}
        lines += [
            "",
            f"**{names.get(row['candidate_id'], row['candidate_id'])}** "
            f"(`{row['candidate_id']}`)",
            "",
            f"    {row['fastexpr']}",
            "",
            "- Settings: "
            + ", ".join(f"{k} {settings.get(k)}" for k in TUNABLE_SETTING_FIELDS),
            *(f"- {item}" for item in row["diagnosis"]),
        ]

    problems = [
        (names.get(key, key), error)
        for item in report.rounds
        for key, error in item.compile_errors.items()
    ]
    failures = [
        f"Round {item.get('iteration')}: {item.get('status')}: {item.get('error')}"
        for item in report.planning_failures
    ]
    if problems or failures:
        lines += ["", "## Problems", ""]
        lines += [f"- {name}: {error}" for name, error in problems]
        lines += [f"- {item}" for item in failures]
    return "\n".join(lines) + "\n"
