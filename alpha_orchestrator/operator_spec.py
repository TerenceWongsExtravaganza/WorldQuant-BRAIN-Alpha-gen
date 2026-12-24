"""What each FASTEXPR operator takes and returns.

The spec is derived from the signatures in the operator catalog, so an
operator that BRAIN adds later is covered after ``refresh-operators``. Only
signatures that BRAIN writes irregularly are corrected here.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from functools import lru_cache
from typing import Literal, Optional

from .models import OperatorRecord


ParameterKind = Literal["data", "vector", "group", "window", "number", "flag", "text"]
OutputKind = Literal["MATRIX", "GROUP"]

KIND_MEANINGS: dict[str, str] = {
    "data": "MATRIX field, expression or number: one value per stock per day",
    "vector": "raw VECTOR field: many values per stock per day",
    "group": "grouping such as industry, or an operator that returns a group",
    "window": "whole number of days (or count), 1 or more",
    "number": "constant number",
    "flag": "true or false",
    "text": "fixed word or quoted text",
}


@dataclass(frozen=True)
class Parameter:
    name: str
    kind: ParameterKind
    # BRAIN rejects optional parameters passed without their name.
    keyword: bool = False
    required: bool = True
    default: Optional[str] = None
    # Whether text is written with quotes: driver="gaussian" or driver=gaussian.
    quoted: bool = False
    choices: tuple[str, ...] = ()


@dataclass(frozen=True)
class OperatorSpec:
    name: str
    parameters: tuple[Parameter, ...]
    output: OutputKind = "MATRIX"
    # The leading inputs can repeat: max(x, y, ...).
    variadic: bool = False

    @property
    def required_count(self) -> int:
        return sum(parameter.required for parameter in self.parameters)

    @property
    def signature(self) -> str:
        parts = []
        for parameter in self.parameters:
            text = f"{parameter.name}: {parameter.kind}"
            if parameter.choices:
                text += f" ({'|'.join(parameter.choices)})"
            if not parameter.required:
                text += f" = {parameter.default}"
            if self.variadic and parameter.required and parameter.name == "y":
                text += ", ..."
            parts.append(text)
        output = "group" if self.output == "GROUP" else "data"
        return f"{self.name}({', '.join(parts)}) -> {output}"


_DISTRIBUTIONS = ("gaussian", "cauchy", "uniform")
_WINDOW_NAMES = {"d", "k", "lookback"}
_GROUP_NAMES = {"group", "g1", "g2"}
_GROUP_OUTPUTS = {"bucket", "densify", "group_cartesian_product"}
# Descriptions say these take two or more inputs; the signatures show two.
_VARIADIC = {"add", "subtract"}

# Signatures BRAIN documents in a form that cannot be read directly.
_IRREGULAR_SIGNATURES = {
    "if_else": "if_else(input1, input2, input3)",
    "bucket": 'bucket(x, range="0, 1, 0.1", skipBoth=false, NaNGroup=false)',
}


def _call_arguments(definition: str, name: str) -> Optional[list[str]]:
    """Split ``name(a, b(c, d), e="1, 2")`` into its top-level arguments."""

    match = re.search(rf"\b{re.escape(name)}\s*\(", definition)
    if not match:
        return None
    parts, current, depth, quoted = [], "", 0, False
    for character in definition[match.end():]:
        if character == '"':
            quoted = not quoted
        elif not quoted:
            if character == ")" and depth == 0:
                parts.append(current)
                return [part.strip() for part in parts if part.strip()]
            if character == "," and depth == 0:
                parts.append(current)
                current = ""
                continue
            depth += (character == "(") - (character == ")")
        current += character
    return None


def _parameter(operator: str, part: str) -> Parameter:
    name, has_default, default = (piece.strip() for piece in part.partition("="))
    if operator == "densify":
        return Parameter(name, "group")
    if name in _GROUP_NAMES:
        return Parameter(name, "group")
    if name in _WINDOW_NAMES:
        # "lookback = d" names the option but gives no value to fall back on.
        optional = bool(has_default) and default != "d"
        return Parameter(
            name,
            "window",
            keyword=bool(has_default),
            required=not optional,
            default=default if optional else None,
        )
    if not has_default:
        if name.replace(".", "", 1).isdigit():
            return Parameter("n", "number")
        return Parameter(name, "vector" if operator.startswith("vec_") else "data")
    bare = default.strip('"')
    if bare.lower() in {"true", "false"}:
        return Parameter(name, "flag", True, False, bare.lower())
    is_number = re.fullmatch(r"-?\d+(?:\.\d+)?", bare) is not None
    kind: ParameterKind = "number" if is_number else "text"
    return Parameter(
        name,
        kind,
        keyword=True,
        required=False,
        default=default,
        quoted=kind == "text" and default.startswith('"'),
        choices=_DISTRIBUTIONS if name == "driver" else (),
    )


@lru_cache(maxsize=None)
def _build(name: str, category: str, definition: str) -> Optional[OperatorSpec]:
    definition = _IRREGULAR_SIGNATURES.get(name, definition)
    definition = definition.replace("“", '"').replace("”", '"')
    arguments = _call_arguments(definition, name)
    if arguments is None:
        # Comparisons are documented as "input1 > input2".
        if category.lower() == "logical" and re.search(
            r"input1\s*\S+\s*input2", definition
        ):
            arguments = ["input1", "input2"]
        else:
            return None
    # Repeatable inputs are marked "..." or "..", sometimes without a comma.
    variadic = name in _VARIADIC or any(
        ".." in part and "=" not in part for part in arguments
    )
    cleaned = [
        part if "=" in part else part.replace("..", "").strip(" .")
        for part in arguments
    ]
    return OperatorSpec(
        name=name,
        parameters=tuple(_parameter(name, part) for part in cleaned if part),
        output="GROUP" if name in _GROUP_OUTPUTS else "MATRIX",
        variadic=variadic,
    )


def operator_spec(operator: OperatorRecord) -> Optional[OperatorSpec]:
    """The operator's typed spec, or None if its signature cannot be read."""

    if not operator.definitions:
        return None
    return _build(operator.name, operator.category or "", operator.definitions[0])


def describe_operator(operator: OperatorRecord) -> dict[str, object]:
    """The catalog record plus its typed signature, for the planner model."""

    spec = operator_spec(operator)
    record = operator.model_dump(mode="json")
    record["signature"] = spec.signature if spec else None
    return record


def render_operator_table(operators: list[OperatorRecord]) -> str:
    """Markdown table of every operator's inputs and output."""

    lines = [
        "# Operator inputs and outputs",
        "",
        "Generated with `python run_alpha_research.py operators --output "
        "docs/OPERATORS.md`. The compiler enforces these before anything is "
        "sent to BRAIN.",
        "",
        *(f"- **{kind}**: {meaning}" for kind, meaning in KIND_MEANINGS.items()),
    ]
    category = None
    for operator in operators:
        if "REGULAR" not in operator.scopes:
            continue
        if operator.category != category:
            category = operator.category
            lines += ["", f"## {category}", "", "| Operator | What it does |", "|---|---|"]
        spec = operator_spec(operator)
        signature = spec.signature if spec else " ".join(operator.definitions[:1])
        summary = operator.description.split("\n")[0]
        summary = re.split(r"(?<=[a-z)])\. ", summary)[0].rstrip(".")
        cells = [f"`{signature}`", summary]
        lines.append(
            "| " + " | ".join(cell.replace("|", "\\|") for cell in cells) + " |"
        )
    return "\n".join(lines) + "\n"
