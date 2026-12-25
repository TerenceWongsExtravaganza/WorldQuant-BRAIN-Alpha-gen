"""Screen simulated alphas against BRAIN's Power Pool rules.

A pure Power Pool alpha follows different rules from a regular one: a lower
Sharpe bar, tighter limits on operators and fields, and no self or production
correlation check. Fitness and the IS ladder only produce warnings. An alpha
the regular gates reject can therefore still be a Power Pool candidate.

The screen reads results already on disk, so it needs no login. It cannot see
Power Pool correlation or theme rules, which stay listed under ``to_check``:
a candidate is something to check on BRAIN, never something ready to submit.

Rules, from BRAIN's Help Center (September 2026):
https://support.worldquantbrain.com/hc/en-us/articles/42600981465367
https://support.worldquantbrain.com/hc/en-us/articles/37443810800535
"""

from __future__ import annotations

import re
from typing import Any, Iterable, Mapping, Optional

from pydantic import BaseModel

from .models import EvaluationThresholds

# Neither counts toward the operator limit.
FREE_OPERATORS = frozenset({"ts_backfill", "group_backfill"})
# None of these count toward the field limit. BRAIN also lets underutilized
# simulations use them without spending the daily limit.
SUPPORT_FIELDS = frozenset(
    {
        "country", "industry", "subindustry", "currency", "market",
        "sector", "exchange", "split", "adjfactor",
    }
)
# Failing one of these does not block a Power Pool alpha. LOW_SHARPE is here
# because the screen applies Power Pool's own Sharpe bar. BRAIN's rules do not
# mention LOW_2Y_SHARPE, so it is reported as a warning. Any other failed
# check, including one this list has never seen, rejects the alpha.
WARNING_ONLY_CHECKS = frozenset(
    {
        "LOW_SHARPE", "LOW_FITNESS", "IS_LADDER_SHARPE", "LOW_2Y_SHARPE",
        "CONCENTRATED_WEIGHT", "SELF_CORRELATION", "PROD_CORRELATION",
    }
)

_TOKEN = re.compile(
    r"""
    (?P<string>"[^"]*"|'[^']*')
  | (?P<number>\d+\.?\d*(?:[eE][+-]?\d+)?|\.\d+)
  | (?P<name>[A-Za-z_]\w*)
  | (?P<infix>\|\||&&|==|!=|<=|>=|[-+*/^<>?!])
  | (?P<other>[(),=;:])
    """,
    re.VERBOSE,
)
_CONSTANTS = frozenset({"true", "false", "nan"})


class PowerPoolLimits(BaseModel):
    min_sharpe: float = 1.0
    min_turnover: float = 0.01
    max_turnover: float = 0.70
    max_operators: int = 8
    max_fields: int = 3


def expression_usage(expression: str) -> tuple[int, list[str]]:
    """Operators used (repeats counted) and distinct data fields.

    Arithmetic and comparison symbols count as operators too. A minus sign
    directly on a number, as in ``-1``, does not.
    """

    tokens = [
        (match.lastgroup, match.group())
        for match in _TOKEN.finditer(expression)
        if match.lastgroup != "string"
    ]
    operators = 0
    fields: list[str] = []
    variables: set[str] = set()
    depth = 0
    for index, (kind, text) in enumerate(tokens):
        following = tokens[index + 1] if index + 1 < len(tokens) else (None, "")
        previous = tokens[index - 1] if index else (None, "")
        if text == "(":
            depth += 1
        elif text == ")":
            depth -= 1
        elif kind == "infix":
            operand_before = previous[0] in {"name", "number"} or previous[1] == ")"
            if not (text == "-" and not operand_before and following[0] == "number"):
                operators += 1
        elif kind == "name":
            if following[1] == "(":
                operators += text not in FREE_OPERATORS
            elif following[1] == "=":
                if depth == 0:
                    variables.add(text)  # name = ...; not an option like lookback=5
            elif (
                text.lower() not in _CONSTANTS
                and text not in variables
                and text not in SUPPORT_FIELDS
                and text not in fields
            ):
                fields.append(text)
    return operators, fields


def screen(
    row: Mapping[str, Any],
    *,
    limits: Optional[PowerPoolLimits] = None,
    thresholds: Optional[EvaluationThresholds] = None,
    max_plausible_sharpe: float = 5.0,
    underutilized: Optional[Mapping[str, Optional[bool]]] = None,
) -> dict[str, Any]:
    """Judge one ``results.jsonl`` row. Missing numbers never pass."""

    limits = limits or PowerPoolLimits()
    thresholds = thresholds or EvaluationThresholds()
    reasons: list[str] = []
    if not row.get("alpha_id"):
        reasons.append("no BRAIN alpha")
    sharpe, turnover = _number(row.get("sharpe")), _number(row.get("turnover"))
    if sharpe is None or sharpe < limits.min_sharpe:
        reasons.append(f"Sharpe {sharpe} is below {limits.min_sharpe}")
    elif sharpe > max_plausible_sharpe:
        reasons.append(f"Sharpe {sharpe} is implausible, likely an artefact")
    if turnover is None or not limits.min_turnover <= turnover <= limits.max_turnover:
        reasons.append(
            f"turnover {turnover} is outside "
            f"{limits.min_turnover}..{limits.max_turnover}"
        )
    held = _number(row.get("holdings"))
    if held is not None and held < thresholds.min_holdings:
        reasons.append(f"holds {held:g} stocks, below {thresholds.min_holdings}")
    if (row.get("pnl_check") or {}).get("result") == "FAIL":
        reasons.append("PnL looks like an artefact")

    operators, fields = expression_usage(str(row.get("fastexpr") or ""))
    if operators > limits.max_operators:
        reasons.append(f"{operators} operators, above {limits.max_operators}")
    if len(fields) > limits.max_fields:
        reasons.append(f"{len(fields)} fields, above {limits.max_fields}")
    failed = {str(name).upper() for name in row.get("failed_checks") or []}
    blocking = sorted(failed - WARNING_ONLY_CHECKS)
    if blocking:
        reasons.append("failed " + ", ".join(blocking))

    tags = [(underutilized or {}).get(name) for name in fields]
    return {
        "candidate": not reasons,
        "reasons": reasons,
        "warnings": sorted(failed & WARNING_ONLY_CHECKS),
        "operators": operators,
        "fields": fields,
        # None when any field's tag is unknown.
        "all_fields_underutilized": (
            False if False in tags else None if None in tags or not tags else True
        ),
        "to_check": ["POWER_POOL_CORRELATION", "POWER_POOL_THEME"]
        + ([] if row.get("pnl_check") else ["PNL_ARTEFACT"]),
    }


def candidates(rows: Iterable[Mapping[str, Any]], **options: Any) -> list[dict[str, Any]]:
    """The rows that pass the screen, best Sharpe first, one per alpha."""

    found: dict[str, dict[str, Any]] = {}
    for row in rows:
        verdict = screen(row, **options)
        if verdict["candidate"]:
            found[row["alpha_id"]] = {**row, "power_pool": verdict}
    return sorted(found.values(), key=lambda row: float(row["sharpe"]), reverse=True)


def _number(value: Any) -> Optional[float]:
    try:
        number = float(value)
    except (TypeError, ValueError):
        return None
    return number if number == number else None
