"""Generate an LLM-friendly Markdown reference for BRAIN FASTEXPR operators."""

from __future__ import annotations

import argparse
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Iterable

import pandas as pd


CATEGORY_PURPOSES = {
    "Arithmetic": (
        "Element-wise mathematical transformations and combinations. Use these "
        "to construct, scale, or reshape a raw signal."
    ),
    "Logical": (
        "Boolean comparisons and conditional selection. Use these to gate a "
        "signal or express rule-based market conditions."
    ),
    "Time Series": (
        "Operations across each instrument's historical observations. Use these "
        "for trends, changes, rolling statistics, persistence, and temporal risk."
    ),
    "Cross Sectional": (
        "Operations comparing instruments on the same date. Use these to rank, "
        "normalize, or neutralize a signal across the current universe."
    ),
    "Vector": (
        "Aggregation of VECTOR data fields into scalar matrix values. Apply one "
        "of these before scalar operators when a data field is vector-valued."
    ),
    "Transformational": (
        "State, bucketing, filtering, and signal-shaping transformations. Use "
        "these to control when and how an alpha changes."
    ),
    "Group": (
        "Within-group aggregation, ranking, filling, and neutralization. Use "
        "these to compare instruments within industries, sectors, or custom groups."
    ),
    "Special": (
        "Specialized platform operations that do not fit the general operator "
        "families. Read each operator's constraints carefully."
    ),
    "Reduce": (
        "Row-wise reduction across multiple inputs. Use these to collapse a set "
        "of related signals into one value per instrument and date."
    ),
}

SCOPE_EXPLANATIONS = {
    "REGULAR": "available in a Regular Alpha expression",
    "SELECTION": "available in the Selection expression of a SuperAlpha",
    "COMBO": "available in the Combo expression of a SuperAlpha",
}


def _clean_text(value: object) -> str:
    if value is None or pd.isna(value):
        return ""
    text = str(value).replace("\r\n", "\n").replace("\r", "\n").strip()
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text


def _unique_text(values: Iterable[object]) -> list[str]:
    result: list[str] = []
    for value in values:
        cleaned = _clean_text(value)
        if cleaned and cleaned not in result:
            result.append(cleaned)
    return result


def _anchor(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")


def render_operator_reference(
    operators: pd.DataFrame,
    *,
    generated_at: datetime | None = None,
) -> str:
    """Render the DataFrame returned by ``ace.get_operators`` as Markdown."""

    required = {"name", "category", "scope", "definition", "description"}
    missing = sorted(required.difference(operators.columns))
    if missing:
        raise ValueError(f"Operator response is missing columns: {', '.join(missing)}")

    frame = operators.copy()
    for column in required:
        frame[column] = frame[column].map(_clean_text)

    frame = frame[frame["name"] != ""].drop_duplicates().reset_index(drop=True)
    generated_at = generated_at or datetime.now(timezone.utc)

    operator_count = frame["name"].nunique()
    categories = sorted(frame["category"].replace("", "Uncategorized").unique())
    scopes = sorted(scope for scope in frame["scope"].unique() if scope)

    lines = [
        "# WorldQuant BRAIN FASTEXPR Operator Reference",
        "",
        (
            f"> Generated from the authenticated BRAIN `/operators` API on "
            f"{generated_at.astimezone().isoformat(timespec='seconds')}."
        ),
        (
            f"> Account-specific snapshot: **{operator_count} unique operators**, "
            f"**{len(categories)} categories**, scopes: "
            f"**{', '.join(scopes) or 'not reported'}**."
        ),
        "",
        "## How an LLM should use this reference",
        "",
        "1. Choose only operators whose listed scope matches the expression being generated.",
        "2. Copy the API-provided syntax; do not invent parameters or parameter names.",
        "3. Match operators to the data-field type. In particular, aggregate a VECTOR field "
        "with a Vector operator before applying scalar Time Series or Cross Sectional operators.",
        "4. Treat `d` as a historical lookback/window where the signature uses it; other "
        "parameters retain the meaning described by the API.",
        "5. Confirm that the selected region, universe, delay, and data fields are compatible "
        "before simulation.",
        "",
        "## Scope meanings",
        "",
    ]

    for scope, explanation in SCOPE_EXPLANATIONS.items():
        lines.append(f"- **{scope}** — {explanation}.")

    lines.extend(["", "## Category guide", ""])
    for category in categories:
        purpose = CATEGORY_PURPOSES.get(
            category,
            "Operators grouped by the BRAIN API under this category.",
        )
        lines.append(f"- **{category}** — {purpose}")

    lines.extend(["", "## Contents", ""])
    for category in categories:
        category_frame = frame[
            frame["category"].replace("", "Uncategorized") == category
        ]
        lines.append(
            f"- [{category}](#{_anchor(category)}) "
            f"({category_frame['name'].nunique()} operators)"
        )

    for category in categories:
        category_frame = frame[
            frame["category"].replace("", "Uncategorized") == category
        ]
        lines.extend(
            [
                "",
                f"## {category}",
                "",
                CATEGORY_PURPOSES.get(
                    category,
                    "Operators grouped by the BRAIN API under this category.",
                ),
            ]
        )

        for name, group in category_frame.groupby("name", sort=True):
            definitions = _unique_text(group["definition"])
            descriptions = _unique_text(group["description"])
            operator_scopes = sorted(scope for scope in group["scope"].unique() if scope)
            levels = _unique_text(group["level"]) if "level" in group else []
            documentation = (
                _unique_text(group["documentation"])
                if "documentation" in group
                else []
            )

            lines.extend(["", f"### `{name}`", ""])
            if definitions:
                lines.extend(["**Syntax**", "", "```text", *definitions, "```", ""])
            else:
                lines.extend(["**Syntax:** Not supplied by the API.", ""])

            lines.append(
                f"**Scopes:** {', '.join(f'`{scope}`' for scope in operator_scopes) or 'Not reported'}"
            )
            if levels:
                lines.append(f"**Access level:** {', '.join(levels)}")
            if documentation:
                lines.append(
                    "**Additional API documentation:** "
                    + ", ".join(f"`{path}`" for path in documentation)
                )

            lines.extend(["", "**What it does and why to use it**", ""])
            if descriptions:
                for index, description in enumerate(descriptions):
                    if index:
                        lines.append("")
                    lines.append(description)
            else:
                lines.append(
                    "The API did not provide a description. Use only according to "
                    "the listed signature and platform documentation."
                )

    lines.extend(
        [
            "",
            "## Generation notes",
            "",
            "- This is an account-specific snapshot; operator access can change.",
            "- Definitions and descriptions are sourced from the BRAIN API.",
            "- Category-purpose text and LLM usage guidance are explanatory annotations.",
            "- Regenerate this file after platform or account-access changes.",
            "",
        ]
    )
    return "\n".join(lines)


def generate_reference(output_path: Path) -> tuple[int, Path]:
    """Authenticate through ACE, fetch operators, and write the reference."""

    import ace_lib as ace

    session = ace.start_session()
    operators = ace.get_operators(session)
    markdown = render_operator_reference(operators)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(markdown, encoding="utf-8")
    return operators["name"].nunique(), output_path


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Fetch your available BRAIN operators and create an LLM Markdown reference"
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("brain_operators_reference.md"),
        help="Markdown output path (default: brain_operators_reference.md)",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = _build_parser().parse_args(argv)
    try:
        count, output_path = generate_reference(args.output)
    except Exception as exc:
        print(f"Failed to generate operator reference: {exc}")
        return 1
    print(f"Wrote {count} operators to {output_path.resolve()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
