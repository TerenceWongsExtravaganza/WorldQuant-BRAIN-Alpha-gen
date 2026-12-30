"""High-volume template mode.

Instead of asking the LLM planner for a few alphas per round, expand a set of
expression templates across every type-compatible field, window and group,
compile each expression locally (free), then keep every BRAIN simulation slot
busy with full multi-simulation batches. Correlation is checked only for the
alphas that already pass every other gate.

Results are appended to ``results.jsonl`` as they arrive, so a run can be
stopped and resumed without simulating anything twice.
"""

from __future__ import annotations

import json
import logging
import math
import random
import re
import time
from dataclasses import dataclass, field as dataclass_field
from datetime import datetime, timezone
from functools import partial
from itertools import product
from pathlib import Path
from typing import Any, Callable, Iterable, Iterator, Optional

from .brain import BrainExecutor, _simulation_key, average_holdings
from .campaign_feedback import COST_SENSITIVE_REGIONS
from .fastexpr import BUILTIN_FIELDS, ExpressionValidationError, FastExprCompiler
from .models import (
    AlphaCandidate,
    BrainConfig,
    EvaluationThresholds,
    ExpressionNode,
    FieldRecord,
    SimulationOutcome,
    SimulationPolicy,
)
from .operator_spec import operator_spec

logger = logging.getLogger(__name__)

# Slots: {x} a data field, {d} a window length, {g} a group.
DEFAULT_TEMPLATES: tuple[str, ...] = (
    "rank(ts_mean({x}, {d}))",
    "rank(ts_zscore({x}, {d}))",
    "rank(ts_delta({x}, {d}))",
    "reverse(rank(ts_delta({x}, {d})))",
    "rank(ts_decay_linear({x}, {d}))",
    "rank(ts_av_diff({x}, {d}))",
    "rank(ts_ir({x}, {d}))",
    "reverse(rank(ts_std_dev({x}, {d})))",
    "rank(divide(ts_delta({x}, {d}), ts_std_dev({x}, {d})))",
    "rank(ts_rank(ts_backfill({x}, lookback=60), {d}))",
    "group_rank(ts_mean({x}, {d}), {g})",
    "group_rank(ts_zscore({x}, {d}), {g})",
    "group_rank(ts_rank({x}, {d}), {g})",
    "reverse(group_rank(ts_delta({x}, {d}), {g}))",
    "group_neutralize(ts_zscore({x}, {d}), {g})",
    "group_neutralize(ts_decay_linear(rank({x}), {d}), {g})",
    "group_zscore(ts_av_diff({x}, {d}), {g})",
    "ts_decay_linear(group_rank(ts_backfill({x}, lookback=60), {g}), {d})",
    "rank(winsorize(ts_zscore({x}, {d}), std=4))",
    "reverse(group_rank(ts_ir({x}, {d}), {g}))",
    # Two related fields ({y} is another field from the same dataset):
    # combinations are much less likely to duplicate existing alphas.
    "rank(ts_zscore(subtract({x}, {y}), {d}))",
    "group_rank(ts_rank(divide({x}, {y}), {d}), {g})",
    "reverse(rank(ts_corr({x}, {y}, {d})))",
    "group_neutralize(ts_regression({x}, {y}, {d}), {g})",
    # Conditional: only update the position when the related field moves
    # unusually, which also cuts turnover.
    "trade_when(greater(abs(ts_zscore({y}, 20)), 1), group_rank(ts_mean({x}, {d}), {g}), -1)",
    "trade_when(not_equal(ts_delta({y}, 1), 0), rank(ts_zscore({x}, {d})), -1)",
)
# Each field is paired with this many others from its dataset for {y}.
PARTNERS_PER_FIELD = 3
DEFAULT_WINDOWS: tuple[int, ...] = (20, 60, 120, 250)
DEFAULT_GROUPS: tuple[str, ...] = ("industry", "subindustry")
# Windows for regions where trading costs dominate: slow signals only.
LOW_TURNOVER_WINDOWS: tuple[int, ...] = (60, 120, 250)

_TOKEN = re.compile(
    r"\s*(?:(?P<number>-?\d+(?:\.\d+)?)|(?P<text>\x22[^\x22]*\x22)|(?P<name>[A-Za-z_][A-Za-z0-9_]*)|(?P<sym>[(),=]))"
)

# Distribution names BRAIN writes without quotes: quantile(x, driver=gaussian).
_BARE_WORDS = {"gaussian", "cauchy", "uniform"}


def _literal(default: str) -> ExpressionNode:
    text = default.strip('"')
    if text in {"true", "false"}:
        return ExpressionNode(kind="literal", literal=text == "true")
    if re.fullmatch(r"-?\d+(?:\.\d+)?", text):
        return ExpressionNode(
            kind="literal", literal=float(text) if "." in text else int(text)
        )
    return ExpressionNode(kind="literal", literal=text)


def parse_expression(text: str, compiler: FastExprCompiler) -> ExpressionNode:
    """Parse FASTEXPR text such as ``rank(ts_mean(close, 20))`` into a node.

    Keyword options (``std=4``) are placed at their position in the
    operator's signature, since the compiler takes positional arguments and
    writes the names back itself.
    """

    tokens: list[tuple[str, str]] = []
    position = 0
    while position < len(text):
        if text[position:].strip() == "":
            break
        match = _TOKEN.match(text, position)
        if not match:
            raise ExpressionValidationError(
                f"cannot parse {text!r} at {text[position:position + 20]!r}"
            )
        kind = match.lastgroup or ""
        tokens.append((kind, match.group(kind)))
        position = match.end()

    index = 0

    def peek() -> tuple[str, str] | None:
        return tokens[index] if index < len(tokens) else None

    def take(expected: str | None = None) -> tuple[str, str]:
        nonlocal index
        token = peek()
        if token is None or (expected is not None and token[1] != expected):
            raise ExpressionValidationError(
                f"expected {expected!r} in {text!r}, got {token!r}"
            )
        index += 1
        return token

    def node() -> ExpressionNode:
        kind, value = take()
        if kind == "number":
            number = float(value)
            literal = int(number) if number.is_integer() and "." not in value else number
            return ExpressionNode(kind="literal", literal=literal)
        if kind == "text":
            return ExpressionNode(kind="literal", literal=value.strip('"'))
        if kind != "name":
            raise ExpressionValidationError(f"unexpected {value!r} in {text!r}")
        if value in _BARE_WORDS:
            return ExpressionNode(kind="literal", literal=value)
        if value in {"true", "false"}:
            return ExpressionNode(kind="literal", literal=value == "true")
        nxt = peek()
        if nxt is None or nxt[1] != "(":
            if value in BUILTIN_FIELDS:
                return ExpressionNode(kind="literal", literal=value)
            return ExpressionNode(kind="field", field_id=value)
        take("(")
        positional: list[ExpressionNode] = []
        keywords: dict[str, ExpressionNode] = {}
        while peek() is not None and peek()[1] != ")":
            if (
                peek()[0] == "name"
                and index + 1 < len(tokens)
                and tokens[index + 1][1] == "="
            ):
                name = take()[1]
                take("=")
                keywords[name] = node()
            else:
                positional.append(node())
            if peek() is not None and peek()[1] == ",":
                take(",")
        take(")")
        arguments = list(positional)
        if keywords:
            operator = compiler.operator_map.get(value)
            spec = operator_spec(operator) if operator else None
            parameters = list(spec.parameters) if spec else []
            names = [parameter.name for parameter in parameters]
            for name in keywords:
                if name not in names:
                    raise ExpressionValidationError(
                        f"{value} has no option {name!r}"
                    )
            first = len(positional)
            if spec is not None and spec.variadic:
                first = spec.required_count
            last = max(names.index(name) for name in keywords)
            for parameter in parameters[first : last + 1]:
                argument = keywords.pop(parameter.name, None)
                if argument is None:
                    if parameter.default is None:
                        raise ExpressionValidationError(
                            f"{value}: {parameter.name!r} is missing"
                        )
                    # The compiler takes arguments by position, so an option
                    # that was skipped is written out with its default.
                    argument = _literal(parameter.default)
                arguments.append(argument)
            if keywords:
                raise ExpressionValidationError(
                    f"{value}: {', '.join(keywords)} given twice"
                )
        return ExpressionNode(kind="operator", operator=value, arguments=arguments)

    result = node()
    if peek() is not None:
        raise ExpressionValidationError(f"trailing text in {text!r}")
    return result


# Identifier-like fields (names, links, codes) give meaningless "signals":
# a company-name field once scored Sharpe 11 by encoding row order.
NON_SIGNAL_FIELD = re.compile(
    r"(?:^|_)(?:name|names|url|urls|link|links|website|ticker|cusip|isin|sedol)(?:_|\s|$)"
    r"|company name|web ?link|url of"
    # Codes, dates and provenance flags are numbers, but not quantities.
    r"|currency[_ ](?:code|type)|integer code|\bidentifier\b"
    r"|(?:^|_)date(?:_utc)?(?:\s|$)|\bthe (?:utc )?date marking"
    r"|forecast_actual_(?:\w+_)?(?:flag|indicator)"
    r"|flag indicating whether the value is"
    r"|\b1 ?= ?yes\b|\b0 ?= ?no\b",
    re.IGNORECASE,
)


def invert(text: str) -> str:
    """The expression with its sign flipped, unwrapping a leading reverse()."""

    if text.startswith("reverse(") and text.endswith(")"):
        inner = text[len("reverse("):-1]
        depth = 0
        for character in inner:
            depth += character == "("
            depth -= character == ")"
            if depth < 0:
                break
        else:
            if depth == 0:
                return inner
    return f"reverse({text})"


_WINDOW_STEPS = {5: 20, 10: 20, 20: 60, 22: 66, 60: 120, 66: 120, 120: 250}


def _lengthen_windows(text: str) -> str:
    """Move every time-series window one step longer (20 -> 60 -> 120 -> 250)."""

    def step(match: re.Match[str]) -> str:
        value = int(match.group(2))
        return f"{match.group(1)}{_WINDOW_STEPS.get(value, value)})"

    return re.sub(r"(\bts_\w+\([^()]*(?:\([^()]*\)[^()]*)*,\s*)(\d+)\)", step, text)


def select_fields(
    fields: Iterable[FieldRecord],
    config: BrainConfig,
    *,
    dataset_ids: Optional[Iterable[str]] = None,
    min_coverage: float = 0.6,
    max_fields: int = 200,
    seed: int = 0,
    dataset_users: Optional[dict[str, float]] = None,
    max_dataset_users: Optional[float] = None,
    underutilized_only: bool = False,
) -> list[FieldRecord]:
    """Numeric fields available for exactly this region, universe and delay.

    Less-crowded data comes first: datasets with fewer BRAIN users, and
    within a dataset the fields used in fewer alphas, since crowded data
    mostly rediscovers alphas BRAIN already has (production correlation
    0.9 to 1.0 in testing).
    """

    allowed = set(dataset_ids or [])
    users = dataset_users or {}
    eligible = [
        item
        for item in fields
        if not NON_SIGNAL_FIELD.search(f"{item.id} {item.description}")
    ]
    eligible = [
        item
        for item in eligible
        if item.type.upper() in {"MATRIX", "VECTOR"}
        and item.instrument_type == config.instrument_type
        and item.region == config.region
        and item.universe == config.universe
        and item.delay == config.delay
        and (not allowed or item.dataset_id in allowed)
        and (item.coverage is None or item.coverage >= min_coverage)
        and (not underutilized_only or item.underutilized is True)
        and (
            max_dataset_users is None
            or users.get(item.dataset_id, 0) <= max_dataset_users
        )
    ]
    # Take fields round-robin across datasets so every dataset is covered,
    # best-covered first within each; ties are shuffled for variety.
    rng = random.Random(seed)
    rng.shuffle(eligible)
    by_dataset: dict[str, list[FieldRecord]] = {}
    for item in sorted(
        eligible, key=lambda item: (item.alpha_count or 0, -(item.coverage or 0))
    ):
        by_dataset.setdefault(item.dataset_id, []).append(item)
    chosen: list[FieldRecord] = []
    queues = [
        by_dataset[dataset]
        for dataset in sorted(by_dataset, key=lambda dataset: users.get(dataset, 0))
    ]
    while queues and len(chosen) < max_fields:
        for queue in list(queues):
            if not queue:
                queues.remove(queue)
                continue
            chosen.append(queue.pop(0))
            if len(chosen) >= max_fields:
                break
    return chosen


# Swapping the first two inputs of these changes nothing.
_SYMMETRIC_OPERATORS = {"ts_corr", "ts_covariance", "multiply", "add", "max", "min"}
# These turn a negated input into a negated output (up to a constant).
_SIGN_PRESERVING_OPERATORS = {
    "rank", "zscore", "winsorize", "reverse", "ts_mean", "ts_delta", "ts_zscore",
    "ts_rank", "ts_av_diff", "ts_decay_linear", "group_rank", "group_zscore",
    "group_neutralize",
}


def _canonical(text: str) -> str:
    """The expression with the inputs of symmetric operators in a fixed order."""

    text = text.strip()
    if not text.endswith(")") or "(" not in text:
        return text
    name, body = text[:-1].split("(", 1)
    arguments, depth, current = [], 0, ""
    for character in body:
        depth += (character == "(") - (character == ")")
        if character == "," and depth == 0:
            arguments.append(current)
            current = ""
        else:
            current += character
    arguments = [_canonical(item) for item in [*arguments, current]]
    if name.strip() in _SYMMETRIC_OPERATORS:
        arguments[:2] = sorted(arguments[:2])
    return f"{name.strip()}({', '.join(arguments)})"


def _swap_is_redundant(template: str, *, sign_mirrors: bool = True) -> bool:
    """True when exchanging {x} and {y} gives the same alpha again.

    Either the template is symmetric (a correlation), or it is a difference
    whose swap only flips the sign, which strong negatives get retested for
    anyway. ``sign_mirrors`` is False where costs make both signs differ.
    """

    swapped = template.replace("{x}", "{t}").replace("{y}", "{x}").replace("{t}", "{y}")
    if _canonical(template) == _canonical(swapped):
        return True
    operators = re.findall(r"(\w+)\(", template)
    if not sign_mirrors or operators.count("subtract") != 1:
        return False
    if not set(operators) <= _SIGN_PRESERVING_OPERATORS | {"subtract"}:
        return False
    inner = re.search(r"subtract\((.*)", template)
    pair = re.sub(r"[{}]", "", inner.group(1)) if inner else ""
    return bool(re.match(r"(?:x, y|rank\(x\), rank\(y\))\)", pair))


SlotOptions = dict[str, list[Any]]
_BUILT_IN_SLOTS = {"x", "y", "z", "d", "g"}


def load_templates(path: Path) -> tuple[list[str], SlotOptions]:
    """Read a template file: a list, or an object that also names its fields.

    ``{"templates": [...], "slots": {...}}`` gives each slot a list of
    options. A plain option fills ``{slot}``. An option that is an object
    fills ``{slot.key}`` for each key, which keeps fields that belong together
    (a call and a put of the same maturity) in the same expression.
    """

    payload = json.loads(Path(path).read_text(encoding="utf-8"))
    if isinstance(payload, list):
        return payload, {}
    slots = payload.get("slots") or {}
    reserved = _BUILT_IN_SLOTS & set(slots)
    if reserved:
        raise ValueError(f"slot names are reserved: {', '.join(sorted(reserved))}")
    empty = [name for name, options in slots.items() if not options]
    if empty:
        raise ValueError(f"slots without options: {', '.join(empty)}")
    return payload["templates"], slots


def fill_slots(templates: Iterable[str], slots: SlotOptions) -> list[str]:
    """Replace named slots with every combination of their options."""

    filled: list[str] = []
    for template in templates:
        names = [name for name in slots if re.search(r"\{%s[.}]" % name, template)]
        for combination in product(*(slots[name] for name in names)):
            text = template
            for name, option in zip(names, combination):
                if isinstance(option, dict):
                    for key, value in option.items():
                        text = text.replace("{%s.%s}" % (name, key), str(value))
                else:
                    text = text.replace("{%s}" % name, str(option))
            left = set(re.findall(r"\{([^{}]*)\}", text)) - _BUILT_IN_SLOTS
            if left:
                raise ValueError(f"unknown slots {sorted(left)} in {template!r}")
            filled.append(text)
    return filled


def expand_templates(
    templates: Iterable[str],
    fields: Iterable[FieldRecord],
    *,
    windows: Iterable[int] = DEFAULT_WINDOWS,
    groups: Iterable[str] = DEFAULT_GROUPS,
    seed: int = 0,
    sign_mirrors: bool = True,
    partners_per_field: int = PARTNERS_PER_FIELD,
    other_fields: Iterable[FieldRecord] = (),
) -> list[str]:
    """Every distinct expression the templates produce, in a mixed order.

    ``{y}`` is another field from the dataset of ``{x}``. ``{z}`` is a field
    from ``other_fields``, drawn at random for each expression, which makes a
    crowded idea more original by mixing in unrelated data.
    """

    others_pool = [item.id for item in other_fields]

    templates = list(templates)
    field_list = list(fields)
    windows = list(windows)
    groups = list(groups)
    expressions: list[str] = []
    seen: set[str] = set()
    rng = random.Random(seed)
    by_dataset: dict[str, list[FieldRecord]] = {}
    for item in field_list:
        by_dataset.setdefault(item.dataset_id, []).append(item)
    partners: dict[str, list[str]] = {}
    for item in field_list:
        others = [other.id for other in by_dataset[item.dataset_id] if other.id != item.id]
        rng.shuffle(others)
        partners[item.id] = others[:partners_per_field]
    for template in templates:
        group_options = groups if "{g}" in template else [None]
        window_options = windows if "{d}" in template else [None]
        pairs = [
            (item, partner)
            for item in field_list
            for partner in (partners[item.id] if "{y}" in template else [None])
        ]
        if "{x}" not in template and "{y}" not in template:
            pairs = [(None, None)]  # every field is already named
        if "{y}" in template and _swap_is_redundant(template, sign_mirrors=sign_mirrors):
            unordered: dict[frozenset[str], tuple[FieldRecord, str]] = {}
            for item, partner in pairs:
                unordered.setdefault(frozenset((item.id, partner)), (item, partner))
            pairs = list(unordered.values())
        for (item, partner), window, group in product(pairs, window_options, group_options):
            text = template
            if item is not None:
                text = text.replace("{x}", item.id)
            if partner is not None:
                text = text.replace("{y}", partner)
            if window is not None:
                text = text.replace("{d}", str(window))
            if group is not None:
                text = text.replace("{g}", group)
            if "{z}" in text:
                choices = [name for name in others_pool if item is None or name != item.id]
                if not choices:
                    raise ValueError("templates with {z} need --partner-datasets")
                text = text.replace("{z}", rng.choice(choices))
            if text not in seen:
                seen.add(text)
                expressions.append(text)
    # Mix templates and fields so every batch covers many ideas.
    random.Random(seed).shuffle(expressions)
    return expressions


# Regions where BRAIN documents CROWDING neutralization. One alpha with a
# setting its region refuses can cancel the whole batch it is sent in.
CROWDING_REGIONS = frozenset({"USA", "EUR", "GLB", "ASI"})


@dataclass
class VolumeSettings:
    config: BrainConfig
    templates: list[str] = dataclass_field(default_factory=lambda: list(DEFAULT_TEMPLATES))
    windows: list[int] = dataclass_field(default_factory=lambda: list(DEFAULT_WINDOWS))
    groups: list[str] = dataclass_field(default_factory=lambda: list(DEFAULT_GROUPS))
    neutralizations: list[str] = dataclass_field(default_factory=list)
    decays: list[int] = dataclass_field(default_factory=list)
    dataset_ids: list[str] = dataclass_field(default_factory=list)
    # Where {z} fields come from, and how many {y} partners each {x} gets.
    partner_dataset_ids: list[str] = dataclass_field(default_factory=list)
    partners_per_field: int = PARTNERS_PER_FIELD
    # Skip datasets with more BRAIN users than this (crowded data).
    max_dataset_users: Optional[float] = None
    # Only fields BRAIN tags underutilized (announced 9 Dec 2026 as not
    # counting toward the daily simulation limit).
    underutilized_only: bool = False
    max_simulations: int = 500
    max_fields: int = 200
    min_coverage: float = 0.6
    # Strong negatives are retested inverted (not in cost-heavy regions).
    flip_sharpe: float = -1.0
    # Near miss: Sharpe at least this share of the bar; smoothed variants follow.
    near_miss_share: float = 0.9
    # Also retest near misses under CROWDING, in CROWDING_REGIONS only.
    crowding_retest: bool = True
    # Results beyond this |Sharpe| are artifacts (identifier fields etc.).
    max_plausible_sharpe: float = 5.0
    # After the last wave, how long to let the correlation engine finish.
    correlation_drain_seconds: float = 1800.0
    # Per-check time limit for the correlation engine.
    correlation_timeout: float = 600.0
    seed: int = 0
    batches_per_wave: int = 2


def _candidate(node: ExpressionNode, settings: BrainConfig, text: str) -> AlphaCandidate:
    return AlphaCandidate(
        name=("Volume " + text)[:200],
        rationale="Template expansion in high-volume mode.",
        expression=node,
        settings=settings,
        settings_role="baseline",
        settings_rationale="Settings chosen by the high-volume run configuration.",
    )


def _row(
    outcome: SimulationOutcome,
    settings: BrainConfig,
    passed: bool,
    *,
    flipped_from: str | None = None,
    generation: int = 0,
) -> dict[str, Any]:
    metrics = outcome.metrics or {}
    tests = outcome.tests or []
    return {
        "time": datetime.now(timezone.utc).isoformat(),
        "key": _simulation_key(
            (outcome.raw_result or {}).get("simulate_data") or {}
        ),
        "fastexpr": outcome.fastexpr,
        "alpha_id": outcome.alpha_id,
        "success": outcome.success,
        "passed_gates": passed,
        "flipped_from": flipped_from,
        "generation": generation,
        "settings": settings.model_dump(mode="json"),
        "sharpe": metrics.get("sharpe"),
        "fitness": metrics.get("fitness"),
        "turnover": metrics.get("turnover"),
        "returns": metrics.get("returns"),
        "margin": metrics.get("margin"),
        "holdings": average_holdings(metrics),
        "failed_checks": [
            str(test.get("name"))
            for test in tests
            if str(test.get("result", "")).upper() == "FAIL"
        ],
        "correlation": {
            str(test.get("name")): {"result": test.get("result"), "value": test.get("value")}
            for test in tests
            if str(test.get("name", "")).upper()
            in {"SELF_CORRELATION", "PROD_CORRELATION"}
        },
    }


class VolumeRunner:
    """Simulate template expansions at full concurrency, resumably."""

    def __init__(
        self,
        *,
        session: Any,
        compiler: FastExprCompiler,
        fields: Iterable[FieldRecord],
        settings: VolumeSettings,
        output_dir: Path,
        policy: SimulationPolicy | None = None,
        thresholds: EvaluationThresholds | None = None,
        log: Callable[[str], None] = print,
        dataset_users: Optional[dict[str, float]] = None,
    ) -> None:
        self.session = session
        self.compiler = compiler
        self.settings = settings
        self.output_dir = Path(output_dir)
        self.base_policy = policy or SimulationPolicy.from_env()
        self.thresholds = thresholds or EvaluationThresholds()
        self.log = log
        fields = list(fields)

        def choose(dataset_ids: list[str]) -> list[FieldRecord]:
            return select_fields(
                fields,
                settings.config,
                dataset_ids=dataset_ids,
                min_coverage=settings.min_coverage,
                max_fields=settings.max_fields,
                seed=settings.seed,
                dataset_users=dataset_users,
                max_dataset_users=settings.max_dataset_users,
                underutilized_only=settings.underutilized_only,
            )

        self.fields = choose(settings.dataset_ids)
        self.other_fields = (
            choose(settings.partner_dataset_ids)
            if settings.partner_dataset_ids
            else []
        )
        self.results_path = self.output_dir / "results.jsonl"
        self.passing_path = self.output_dir / "passing.jsonl"
        self.summary_path = self.output_dir / "summary.json"
        self.correlations_path = self.output_dir / "correlations.jsonl"
        self.power_pool_path = self.output_dir / "power_pool.jsonl"
        self._underutilized = {
            item.id: item.underutilized
            for item in fields
            if (item.region, item.universe, item.delay)
            == (settings.config.region, settings.config.universe, settings.config.delay)
        }
        import threading

        self._lock = threading.Lock()

    # -- planning -------------------------------------------------------
    def settings_variants(self) -> list[BrainConfig]:
        base = self.settings.config
        neutralizations = self.settings.neutralizations or [base.neutralization]
        decays = self.settings.decays or [base.decay]
        return [
            base.model_copy(update={"neutralization": n, "decay": d})
            for n, d in product(neutralizations, decays)
        ]

    def expressions(self) -> list[str]:
        windows = self.settings.windows
        if self.settings.config.region.upper() in COST_SENSITIVE_REGIONS:
            windows = [w for w in windows if w >= min(LOW_TURNOVER_WINDOWS)] or list(
                LOW_TURNOVER_WINDOWS
            )
        return expand_templates(
            self.settings.templates,
            self.fields,
            windows=windows,
            groups=self.settings.groups,
            seed=self.settings.seed,
            partners_per_field=self.settings.partners_per_field,
            other_fields=self.other_fields,
            sign_mirrors=(
                self.settings.config.region.upper() not in COST_SENSITIVE_REGIONS
            ),
        )

    def _rows(self) -> list[dict[str, Any]]:
        rows = []
        if self.results_path.exists():
            for line in self.results_path.read_text(encoding="utf-8").splitlines():
                if not line.strip():
                    continue
                try:
                    rows.append(json.loads(line))
                except json.JSONDecodeError:
                    continue
        return rows

    def _done_keys(self) -> tuple[set[str], float]:
        rows = self._rows()
        keys = {row.get("plan_key") or "" for row in rows}
        return keys, sum(float(row.get("attempts", 1)) for row in rows)

    @staticmethod
    def _alpha_key(plan_key: str) -> str:
        """The plan key with equivalent spellings of the expression merged."""

        text, separator, rest = plan_key.partition("|")
        return _canonical(text) + separator + rest

    def _earlier_keys(self) -> set[str]:
        """Alphas simulated by other runs saved beside this one.

        Only runs of the same region, universe and delay count, so a new
        output folder never spends its budget repeating an older run.
        """

        mine = self.settings.config
        keys: set[str] = set()
        for path in self.output_dir.resolve().parent.glob("*/*.jsonl"):
            if path.parent == self.output_dir.resolve() or not (
                path.name == "results.jsonl" or path.name.startswith("recovered")
            ):
                continue
            with path.open(encoding="utf-8") as handle:
                for line in handle:
                    try:
                        row = json.loads(line)
                        config = BrainConfig.model_validate(row.get("settings") or {})
                    except (ValueError, AttributeError):
                        continue
                    if (config.region, config.universe, config.delay) != (
                        mine.region, mine.universe, mine.delay
                    ):
                        continue
                    key = row.get("plan_key")
                    if not key and row.get("expression"):
                        key = self.plan_key(row["expression"], config)
                    if key:
                        keys.add(self._alpha_key(key))
        return keys

    def _pending_followups(
        self, done: set[str]
    ) -> list[tuple[str, BrainConfig, str, int]]:
        """Follow-ups (flips, near-miss variants) owed by an interrupted run."""

        pending = []
        for row in self._rows():
            text = (row.get("plan_key") or "").split("|", 1)[0]
            try:
                variant = BrainConfig.model_validate(row.get("settings") or {})
            except ValueError:
                continue
            if not text:
                continue
            generation = int(row.get("generation") or (1 if row.get("flipped_from") else 0))
            for child, child_variant in self.followups(text, variant, row, generation):
                if self.plan_key(child, child_variant) not in done:
                    pending.append((child, child_variant, text, generation + 1))
        return pending

    def followups(
        self,
        text: str,
        variant: BrainConfig,
        row: dict[str, Any],
        generation: int,
    ) -> list[tuple[str, BrainConfig]]:
        """Variants worth one more simulation, decided from a result row.

        - A strong negative (Sharpe <= flip_sharpe) is retested with its sign
          inverted, except in cost-dominated regions where the flip loses too.
        - A near miss (Sharpe close to the bar but fitness or turnover
          failing) is retested under another neutralization, under CROWDING
          risk neutralization, with a longer window, and (when turnover is
          meaningful) lightly smoothed.
        - Artifacts are skipped: implausible |Sharpe| or a failed
          concentrated-weight check.
        """

        if row.get("passed_gates"):
            return []
        try:
            sharpe = float(row.get("sharpe"))
        except (TypeError, ValueError):
            return []
        if abs(sharpe) > self.settings.max_plausible_sharpe:
            return []
        if "CONCENTRATED_WEIGHT" in {
            str(name).upper() for name in row.get("failed_checks") or []
        }:
            return []
        fitness = row.get("fitness")
        turnover = row.get("turnover")
        limits = self.thresholds
        children: list[tuple[str, BrainConfig]] = []
        cost_heavy = self.settings.config.region.upper() in COST_SENSITIVE_REGIONS
        if generation == 0 and not cost_heavy and sharpe <= self.settings.flip_sharpe:
            children.append((invert(text), variant))
        near_miss = sharpe >= self.settings.near_miss_share * limits.min_sharpe and (
            (isinstance(fitness, (int, float)) and fitness < limits.min_fitness)
            or (isinstance(turnover, (int, float)) and turnover > limits.max_turnover)
            # Good headline numbers, stopped by e.g. sub-universe Sharpe.
            or bool(row.get("failed_checks"))
        )
        if not near_miss or generation > 1:
            return children
        other = "SUBINDUSTRY" if variant.neutralization != "SUBINDUSTRY" else "INDUSTRY"
        children.append((text, variant.model_copy(update={"neutralization": other})))
        if (
            self.settings.crowding_retest
            and variant.region.upper() in CROWDING_REGIONS
            and variant.neutralization != "CROWDING"
        ):
            children.append(
                (text, variant.model_copy(update={"neutralization": "CROWDING"}))
            )
        longer = _lengthen_windows(text)
        if longer != text:
            children.append((longer, variant))
        if (
            isinstance(turnover, (int, float))
            and turnover >= 0.1
            and not text.startswith("ts_decay_linear(")
        ):
            children.append((f"ts_decay_linear({text}, 5)", variant))
        return children

    @staticmethod
    def plan_key(text: str, settings: BrainConfig) -> str:
        return f"{text}|{settings.neutralization}|{settings.decay}"

    def queue(self, done: set[str]) -> Iterator[tuple[str, BrainConfig]]:
        earlier = self._earlier_keys()
        if earlier:
            self.log(f"Skipping {len(earlier)} alphas simulated by earlier runs")
        for text in self.expressions():
            for variant in self.settings_variants():
                key = self.plan_key(text, variant)
                if key not in done and self._alpha_key(key) not in earlier:
                    yield text, variant

    # -- running --------------------------------------------------------
    def run(self, *, correlation_worker: bool = True) -> dict[str, Any]:
        """Simulate until the budget or the queue runs out.

        Two engines run side by side:

        - the simulation engine keeps every slot busy. The next wave is sent
          as soon as the previous ones leave a slot free, while their last
          batches still run and their results are still being read;
        - the correlation engine (a background thread) checks self and
          production correlation for alphas that pass every other gate,
          one at a time, at BRAIN's pace. It never holds up simulation.
        """

        import threading
        from concurrent.futures import FIRST_COMPLETED, ThreadPoolExecutor, wait

        self.output_dir.mkdir(parents=True, exist_ok=True)
        done, used = self._done_keys()
        limit = self.settings.max_simulations
        slots = self.base_policy.max_concurrent_simulations
        batch = self.base_policy.max_multi_simulation_size
        wave_size = slots * batch * max(1, self.settings.batches_per_wave)
        self.log(
            f"High-volume run: {len(self.fields)} fields, "
            f"{len(self.settings.templates)} templates, {slots} slots x {batch}; "
            f"{used:.0f} of {limit} simulations already used"
        )
        queue = self.queue(done)
        followups = self._pending_followups(done)
        compile_errors = 0
        started = time.monotonic()
        stats: dict[str, Any] = {"simulated": 0, "awaiting_correlation": 0, "followups": 0}
        exhausted = False
        stopping = False

        worker = CorrelationWorker(self) if correlation_worker else None
        if worker is not None:
            worker.start()

        def next_wave(room: int) -> list[tuple[AlphaCandidate, BrainConfig, str, str | None, int]]:
            nonlocal exhausted, compile_errors
            wave = []
            while followups and len(wave) < room:
                text, variant, parent, generation = followups.pop(0)
                compiled = self._compile(text, variant)
                if compiled is not None:
                    wave.append((compiled, variant, text, parent, generation))
            while len(wave) < room and not exhausted:
                try:
                    text, variant = next(queue)
                except StopIteration:
                    exhausted = True
                    break
                compiled = self._compile(text, variant)
                if compiled is None:
                    compile_errors += 1
                    continue
                wave.append((compiled, variant, text, None, 0))
            return wave

        # future -> (wave, alphas still simulating, budget reserved for it)
        in_flight: dict[Any, tuple[list, list[int], int]] = {}
        reserved = 0
        pool = ThreadPoolExecutor(max_workers=4)
        # Waves overlap, so they share one limit on BRAIN's slots. Retries
        # wait for a slot too instead of being refused.
        previous_gate = getattr(self.session, "_simulation_gate", None)
        self._set_simulation_gate(threading.BoundedSemaphore(slots))
        try:
            while True:
                # Launch a wave when the ones out no longer fill every slot.
                busy = sum(math.ceil(left[0] / batch) for _, left, _ in in_flight.values())
                if not stopping and (self.output_dir / "STOP").exists():
                    # Finish what is in flight, send nothing new.
                    self.log("STOP file found: finishing the waves in flight")
                    stats["stopped"] = "STOP file"
                    stopping = True
                if not stopping and busy < slots and len(in_flight) < 4:
                    room = int(min(wave_size, limit - used - reserved))
                    wave = next_wave(room) if room > 0 else []
                    if wave:
                        # Retries of alphas cancelled by a bad neighbour: allow
                        # up to a tenth of the wave, within what is left.
                        retries = int(
                            min(
                                limit - used - reserved - len(wave),
                                max(2, len(wave) // 10),
                            )
                        )
                        remaining = [len(wave)]
                        future = pool.submit(
                            self._simulate,
                            [item[0] for item in wave],
                            max_retries=retries,
                            on_progress=partial(remaining.__setitem__, 0),
                        )
                        reserve = len(wave) + max(retries, 0)
                        in_flight[future] = (wave, remaining, reserve)
                        reserved += reserve
                        continue
                if not in_flight:
                    break
                # Wait for a wave to finish, or for a slot to come free so the
                # next wave can start.
                finished, _ = wait(list(in_flight), timeout=0.2, return_when=FIRST_COMPLETED)
                for future in finished:
                    wave, _left, reserve = in_flight.pop(future)
                    reserved -= reserve
                    outcomes, attempts = future.result()
                    used += attempts
                    if not self._record_wave(wave, outcomes, attempts, done, followups, stats, worker):
                        stopping = True
                    elapsed = (time.monotonic() - started) / 60
                    self.log(
                        f"{used:.0f}/{limit} simulations, "
                        f"{stats['awaiting_correlation']} sent to correlation, "
                        f"{worker.passed if worker else 0} passing, {elapsed:.1f} min"
                    )
                if (exhausted and not followups and not in_flight) or used >= limit:
                    stopping = True
        finally:
            pool.shutdown(wait=True)
            self._set_simulation_gate(previous_gate)
            if worker is not None:
                worker.finish(timeout=self.settings.correlation_drain_seconds)
        if worker is not None:
            stats["correlation"] = worker.counts()
        summary = self.summary(used=used, compile_errors=compile_errors, stats=stats)
        self.summary_path.write_text(json.dumps(summary, indent=2, default=str), encoding="utf-8")
        return summary

    def _set_simulation_gate(self, gate: Any) -> None:
        try:
            self.session._simulation_gate = gate
        except AttributeError:  # a stand-in session without attributes
            pass

    def _record_wave(
        self,
        wave: list,
        outcomes: list[SimulationOutcome],
        attempts: float,
        done: set[str],
        followups: list,
        stats: dict[str, Any],
        worker: "CorrelationWorker | None",
    ) -> bool:
        """Write a finished wave's rows. Returns False when the run should stop."""

        by_id = {item.candidate_id: item for item in outcomes if item.success}
        if len(by_id) < len(wave) / 2:
            # Most of the wave came back empty: usually an expired BRAIN
            # login or an outage. Record nothing as done, so a rerun retries
            # these, and stop instead of burning budget.
            self.log(
                f"Stopping: only {len(by_id)} of {len(wave)} alphas returned "
                "results (expired login or BRAIN outage?). Rerun to resume."
            )
            stats["stopped"] = "most of a wave returned no results"
            return False
        share = attempts / max(len(wave), 1)
        with self._lock, self.results_path.open("a", encoding="utf-8") as results:
            for candidate, variant, text, parent, generation in wave:
                outcome = by_id.get(candidate.id)
                if outcome is None:
                    # Invalid on BRAIN even when simulated alone; mark it done
                    # so it is not retried forever.
                    row = {
                        "time": datetime.now(timezone.utc).isoformat(),
                        "fastexpr": text,
                        "success": False,
                        "passed_gates": False,
                        "flipped_from": parent,
                        "settings": variant.model_dump(mode="json"),
                    }
                else:
                    row = _row(
                        outcome, variant, False,
                        flipped_from=parent, generation=generation,
                    )
                    stats["simulated"] += 1
                    if self.correlation_pending(row):
                        stats["awaiting_correlation"] += 1
                        if worker is not None:
                            worker.submit(row)
                    for child, child_variant in self.followups(
                        text, variant, row, generation
                    ):
                        key = self.plan_key(child, child_variant)
                        if key not in done:
                            done.add(key)
                            followups.append((child, child_variant, text, generation + 1))
                            stats["followups"] += 1
                row["plan_key"] = self.plan_key(text, variant)
                row["attempts"] = share
                results.write(json.dumps(row, default=str) + "\n")
        return True

    def _compile(self, text: str, settings: BrainConfig) -> AlphaCandidate | None:
        try:
            node = parse_expression(text, self.compiler)
            candidate = _candidate(node, settings, text)
            repaired, _ = self.compiler.repair_redundant_vector_reducers(candidate)
            self.compiler.compile(repaired)
            return repaired
        except (ExpressionValidationError, ValueError) as exc:
            logger.debug("skipping %s: %s", text, exc)
            return None

    def _simulate(
        self,
        candidates: list[AlphaCandidate],
        *,
        max_retries: int | None = None,
        on_progress: Callable[[int], None] | None = None,
    ) -> tuple[list[SimulationOutcome], float]:
        count = len(candidates)
        policy = SimulationPolicy.model_construct(
            **{
                **self.base_policy.model_dump(),
                "max_candidates_per_run": count,
                "max_simulation_requests": math.ceil(
                    count / self.base_policy.max_multi_simulation_size
                ) + 1,
            }
        )
        executor = BrainExecutor(
            session=self.session,
            compiler=self.compiler,
            policy=policy,
            thresholds=self.thresholds,
        )
        def progress(phase: str, completed: int, total: int) -> None:
            # Report how many alphas are still simulating: a finished batch
            # frees its slot, and reading results doesn't need one.
            if on_progress is not None:
                on_progress(total - completed if phase == "simulation" else 0)

        try:
            outcomes = executor.simulate(
                candidates,
                include_correlations=False,
                include_yearly_stats=False,
                max_retries=max_retries,
                progress_callback=progress,
            )
        except Exception as exc:  # keep going; the wave is counted as spent
            logger.warning("wave failed: %s", exc)
            return [], float(executor.attempts or count)
        finally:
            if on_progress is not None:
                on_progress(0)
        return outcomes, float(executor.attempts or count)

    def _passes(self, outcome: SimulationOutcome) -> bool:
        from .brain import DeterministicEvaluator

        return DeterministicEvaluator(self.thresholds).evaluate(outcome).accepted

    def correlation_pending(self, row: dict[str, Any]) -> bool:
        """Passed Sharpe, fitness, turnover and every BRAIN check, but a
        correlation check did not complete."""

        limits = self.thresholds
        try:
            sharpe = float(row.get("sharpe"))
            fitness = float(row.get("fitness"))
            turnover = float(row.get("turnover"))
        except (TypeError, ValueError):
            return False
        if not (
            sharpe >= limits.min_sharpe
            and fitness >= limits.min_fitness
            and limits.min_turnover <= turnover <= limits.max_turnover
        ):
            return False
        if row.get("passed_gates") or row.get("failed_checks"):
            return False
        held = row.get("holdings")
        if held is not None and held < limits.min_holdings:
            return False
        correlation = row.get("correlation") or {}
        verdicts = [
            str((correlation.get(name) or {}).get("result", "")).upper()
            for name in ("SELF_CORRELATION", "PROD_CORRELATION")
        ]
        # Not yet checked, or a check that got no answer.
        return any(verdict not in {"PASS", "FAIL"} for verdict in verdicts)

    def recheck_pending_correlations(self, timeout: float | None = None) -> dict[str, int]:
        """Run the correlation engine once over every queued alpha (no simulations)."""

        worker = CorrelationWorker(self, timeout=timeout)
        worker.seed_from_results()
        worker.drain()
        return worker.counts()

    def screen_power_pool(self) -> list[dict[str, Any]]:
        """Rewrite power_pool.jsonl from the saved results (no login needed).

        Separate from passing.jsonl: these alphas may fail the regular gates,
        and still need their Power Pool correlation checked on BRAIN.
        """

        from .power_pool import candidates

        # The correlation engine's PnL verdicts live in their own file.
        pnl_checks = {
            row.get("alpha_id"): row["pnl_check"]
            for row in self._read_jsonl(self.correlations_path)
            if row.get("pnl_check")
        }
        found = candidates(
            (
                {**row, "pnl_check": pnl_checks[row["alpha_id"]]}
                if row.get("alpha_id") in pnl_checks
                else row
                for row in self._rows()
            ),
            thresholds=self.thresholds,
            max_plausible_sharpe=self.settings.max_plausible_sharpe,
            underutilized=self._underutilized,
        )
        if self.output_dir.is_dir():
            self.power_pool_path.write_text(
                "".join(json.dumps(row, default=str) + "\n" for row in found),
                encoding="utf-8",
            )
        return found

    @staticmethod
    def _read_jsonl(path: Path) -> list[dict[str, Any]]:
        rows = []
        if path.exists():
            for line in path.read_text(encoding="utf-8").splitlines():
                try:
                    rows.append(json.loads(line))
                except json.JSONDecodeError:
                    continue
        return rows

    def summary(
        self, *, used: float, compile_errors: int, stats: dict[str, int]
    ) -> dict[str, Any]:
        rows = self._rows()
        scored = [row for row in rows if isinstance(row.get("sharpe"), (int, float))]
        scored.sort(key=lambda row: row["sharpe"], reverse=True)
        failures: dict[str, int] = {}
        for row in scored:
            for name in row.get("failed_checks") or []:
                failures[name] = failures.get(name, 0) + 1
        return {
            "simulations_used": round(used),
            "results": len(rows),
            "with_metrics": len(scored),
            "passing": len(self._read_jsonl(self.passing_path)),
            "power_pool_candidates": len(self.screen_power_pool()),
            "awaiting_correlation": len(CorrelationWorker(self).outstanding()),
            "this_run": stats,
            "compile_skipped_this_run": compile_errors,
            "near_misses": [
                {k: row.get(k) for k in ("fastexpr", "sharpe", "fitness", "turnover", "alpha_id", "failed_checks")}
                for row in scored[:20]
            ],
            "failed_checks": dict(sorted(failures.items(), key=lambda kv: -kv[1])),
            "results_file": str(self.results_path),
            "passing_file": str(self.passing_path),
            "power_pool_file": str(self.power_pool_path),
        }


def pnl_concentration(daily: Any, limits: EvaluationThresholds) -> dict[str, Any]:
    """Fail an alpha whose profit comes from few days or that rarely trades."""

    values = [float(value) for value in daily]
    total = sum(values)
    if not values or total <= 0:
        return {"result": "FAIL", "best_10_day_share": None, "active_day_share": 0.0}
    best = sum(sorted(values, reverse=True)[:10]) / total
    # Count from the first trade, so a dataset with a short history is not
    # mistaken for an alpha that rarely trades.
    first = next(index for index, value in enumerate(values) if value != 0)
    active_days = sum(1 for value in values if value != 0)
    active = active_days / (len(values) - first)
    passed = (
        best <= limits.max_best_10_day_share
        and active >= limits.min_active_day_share
        and active_days >= limits.min_active_days
    )
    return {
        "result": "PASS" if passed else "FAIL",
        "best_10_day_share": round(best, 3),
        "active_day_share": round(active, 3),
        "active_days": active_days,
    }


class CorrelationWorker:
    """The correlation engine: checks queued alphas one at a time.

    It runs beside the simulation engine (as a thread) or on its own
    (``volume --recheck-correlations``). Each alpha is checked against
    self and production correlation with a long time limit; an answer of
    PASS or FAIL is recorded in correlations.jsonl, passes also go to
    passing.jsonl, and an alpha BRAIN did not answer for stays queued for a
    later attempt. Only alphas that passed every other gate are queued.
    """

    def __init__(self, runner: "VolumeRunner", *, timeout: float | None = None) -> None:
        import queue
        import threading

        self.runner = runner
        self.timeout = timeout if timeout is not None else runner.settings.correlation_timeout
        self.queue: "queue.Queue[dict[str, Any]]" = queue.Queue()
        self._stop = threading.Event()
        self._thread: threading.Thread | None = None
        self.checked = 0
        self.passed = 0
        self.artefacts = 0
        self.unanswered: list[dict[str, Any]] = []
        self._decided = {
            row.get("alpha_id")
            for path in (runner.correlations_path, runner.output_dir / "rechecked.jsonl")
            for row in VolumeRunner._read_jsonl(path)
            if (row.get("pnl_check") or {}).get("result") == "FAIL"
            or str((row.get("correlation") or {}).get("PROD_CORRELATION", {}).get("result", "")).upper()
            in {"PASS", "FAIL"}
        }

    def outstanding(self) -> list[dict[str, Any]]:
        return [
            row
            for row in self.runner._rows()
            if row.get("alpha_id")
            and row.get("alpha_id") not in self._decided
            and self.runner.correlation_pending(row)
        ]

    def seed_from_results(self) -> None:
        for row in self.outstanding():
            self.submit(row)

    def submit(self, row: dict[str, Any]) -> None:
        if row.get("alpha_id") and row.get("alpha_id") not in self._decided:
            self.queue.put(row)

    def start(self) -> None:
        import threading

        self.seed_from_results()
        self._thread = threading.Thread(target=self._loop, name="correlation-engine", daemon=True)
        self._thread.start()

    def _loop(self) -> None:
        import queue

        while not self._stop.is_set():
            try:
                row = self.queue.get(timeout=1)
            except queue.Empty:
                continue
            self.check(row)

    def drain(self) -> None:
        import queue

        while True:
            try:
                row = self.queue.get_nowait()
            except queue.Empty:
                return
            self.check(row)

    def finish(self, timeout: float) -> None:
        """Let the queue empty (up to ``timeout`` seconds), then stop."""

        deadline = time.monotonic() + timeout
        while not self.queue.empty() and time.monotonic() < deadline:
            time.sleep(1)
        self._stop.set()
        if self._thread is not None:
            self._thread.join(timeout=max(self.timeout, 1) * 2 + 5)

    def check(self, row: dict[str, Any]) -> None:
        import ace_lib as ace

        alpha_id = row.get("alpha_id")
        if not alpha_id or alpha_id in self._decided:
            return
        limits = self.runner.thresholds
        try:
            pnl_check = pnl_concentration(
                ace.get_daily_pnl(self.runner.session, alpha_id, timeout=self.timeout),
                limits,
            )
        except Exception as exc:  # no PnL means no verdict: never a pass
            logger.warning("PnL check failed for %s: %s", alpha_id, exc)
            self.unanswered.append(row)
            self.runner.log(f"PnL {alpha_id}: no answer yet, left queued")
            return
        if pnl_check["result"] == "FAIL":
            # Artefact: don't spend a correlation check on it.
            self._decided.add(alpha_id)
            with self.runner._lock, self.runner.correlations_path.open(
                "a", encoding="utf-8"
            ) as handle:
                handle.write(json.dumps({**row, "pnl_check": pnl_check}, default=str) + "\n")
            self.artefacts += 1
            self.runner.log(f"PnL {alpha_id}: rejected as an artefact {pnl_check}")
            return
        results: dict[str, Any] = {}
        for name, check, limit in (
            ("SELF_CORRELATION", ace.check_self_corr_test, limits.max_self_correlation),
            ("PROD_CORRELATION", ace.check_prod_corr_test, limits.max_production_correlation),
        ):
            try:
                frame = check(self.runner.session, alpha_id, threshold=limit, timeout=self.timeout)
                record = frame.to_dict(orient="records")[0]
                results[name] = {"result": record.get("result"), "value": record.get("value")}
            except Exception as exc:  # keep the engine alive
                results[name] = {"result": "PENDING", "error": str(exc)}
        verdicts = {str(item.get("result", "")).upper() for item in results.values()}
        if not verdicts <= {"PASS", "FAIL"}:
            # No answer (outage, rate limit): leave it for a later run.
            self.unanswered.append(row)
            self.runner.log(f"Correlation {alpha_id}: no answer yet, left queued")
            return
        self._decided.add(alpha_id)
        passed = verdicts == {"PASS"}
        update = {
            **row, "pnl_check": pnl_check, "correlation": results, "passed_gates": passed
        }
        with self.runner._lock:
            with self.runner.correlations_path.open("a", encoding="utf-8") as handle:
                handle.write(json.dumps(update, default=str) + "\n")
            if passed:
                with self.runner.passing_path.open("a", encoding="utf-8") as handle:
                    handle.write(json.dumps(update, default=str) + "\n")
        self.checked += 1
        self.passed += int(passed)
        self.runner.log(
            f"Correlation {alpha_id}: "
            + ", ".join(f"{k} {v.get('result')} {v.get('value')}" for k, v in results.items())
        )

    def counts(self) -> dict[str, int]:
        return {
            "checked": self.checked,
            "passed": self.passed,
            "artefacts": self.artefacts,
            "still_queued": self.queue.qsize() + len(self.unanswered),
        }
