"""Cache and document WorldQuant BRAIN data fields by dataset."""

from __future__ import annotations

import argparse
import json
import os
import re
import tempfile
import unicodedata
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Optional

import pandas as pd


INDEX_FILENAME = ".field-cache-index.json"


def default_fields_root() -> Path:
    """Return the shared field-cache folder used by the CLI and catalog.

    The committed cache lives in ``Fields/``. A legacy lowercase ``fields/``
    folder is still honoured when it is the only one present, so existing
    checkouts on case-sensitive file systems keep working.
    """

    if Path("Fields").is_dir() or not Path("fields").is_dir():
        return Path("Fields")
    return Path("fields")


def _clean_text(value: Any) -> str:
    if value is None:
        return ""
    try:
        missing = pd.isna(value)
        try:
            if bool(missing):
                return ""
        except (TypeError, ValueError):
            pass
    except (TypeError, ValueError):
        pass
    text = str(value).replace("\r\n", "\n").replace("\r", "\n").strip()
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text


def _slug(value: str, fallback: str) -> str:
    normalized = unicodedata.normalize("NFKD", value)
    ascii_value = normalized.encode("ascii", "ignore").decode("ascii").lower()
    result = re.sub(r"[^a-z0-9]+", "-", ascii_value).strip("-")
    return result or fallback


def _first_value(record: pd.Series, *column_names: str, default: Any = "") -> Any:
    for column_name in column_names:
        if column_name in record.index:
            value = record[column_name]
            cleaned = _clean_text(value)
            if cleaned:
                return value
    return default


def _format_number(value: Any) -> str:
    cleaned = _clean_text(value)
    if not cleaned:
        return "Not reported"
    try:
        number = float(value)
        if number.is_integer():
            return f"{int(number):,}"
        return f"{number:,.6g}"
    except (TypeError, ValueError):
        return cleaned


def _format_flag(value: Any) -> str:
    text = str(value).strip().lower()
    return {"true": "yes", "false": "no"}.get(text, "Not reported")


def _format_coverage(value: Any) -> str:
    cleaned = _clean_text(value)
    if not cleaned:
        return "Not reported"
    try:
        number = float(value)
        if 0 <= number <= 1:
            return f"{number:.6g} ({number:.2%})"
        return f"{number:.6g}"
    except (TypeError, ValueError):
        return cleaned


def _cache_key(
    dataset_id: str,
    instrument_type: str,
    region: str,
    universe: str,
    delay: int,
) -> str:
    return "|".join(
        [dataset_id, instrument_type.upper(), region.upper(), universe.upper(), str(delay)]
    )


def _context_filename(
    instrument_type: str,
    region: str,
    universe: str,
    delay: int,
) -> str:
    parts = [
        _slug(instrument_type, "instrument"),
        _slug(region, "region"),
        _slug(universe, "universe"),
        f"delay-{delay}",
    ]
    return "__".join(parts) + ".md"


def _read_index(fields_root: Path) -> dict[str, str]:
    index_path = fields_root / INDEX_FILENAME
    if not index_path.is_file():
        return {}
    try:
        payload = json.loads(index_path.read_text(encoding="utf-8"))
    except (OSError, ValueError, json.JSONDecodeError):
        return {}
    entries = payload.get("entries", {})
    return entries if isinstance(entries, dict) else {}


def _write_index(fields_root: Path, entries: dict[str, str]) -> None:
    fields_root.mkdir(parents=True, exist_ok=True)
    index_path = fields_root / INDEX_FILENAME
    temporary_path: Optional[Path] = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            dir=fields_root,
            prefix=f".{INDEX_FILENAME}.",
            suffix=".tmp",
            delete=False,
        ) as temporary_file:
            temporary_path = Path(temporary_file.name)
            json.dump(
                {"version": 1, "entries": entries},
                temporary_file,
                indent=2,
                sort_keys=True,
            )
            temporary_file.write("\n")
        os.replace(temporary_path, index_path)
    finally:
        if temporary_path is not None and temporary_path.exists():
            temporary_path.unlink()


def find_cached_dataset_fields(
    dataset_id: str,
    *,
    instrument_type: str = "EQUITY",
    region: str = "USA",
    universe: str = "TOP3000",
    delay: int = 1,
    fields_root: Path | str | None = None,
) -> Optional[Path]:
    """Return a cached Markdown path without making any server requests."""

    root = Path(fields_root) if fields_root is not None else default_fields_root()
    key = _cache_key(dataset_id, instrument_type, region, universe, delay)
    relative_path = _read_index(root).get(key)
    if relative_path:
        candidate = root / relative_path
        if candidate.is_file():
            return candidate

    # Recover gracefully if the index was deleted but the Markdown remains.
    expected_filename = _context_filename(instrument_type, region, universe, delay)
    if root.is_dir():
        for candidate in root.rglob(expected_filename):
            try:
                header = candidate.read_text(encoding="utf-8")[:2000]
            except OSError:
                continue
            if f'dataset_id: {json.dumps(dataset_id)}' in header:
                return candidate
    return None


def _select_dataset_metadata(
    datasets: pd.DataFrame,
    fields: pd.DataFrame,
    dataset_id: str,
) -> pd.Series:
    if not datasets.empty and "id" in datasets:
        matches = datasets[datasets["id"].astype(str) == dataset_id]
        if not matches.empty:
            return matches.iloc[0]

    fallback: dict[str, Any] = {"id": dataset_id}
    if not fields.empty:
        first_field = fields.iloc[0]
        for target, candidates in {
            "name": ("dataset_name",),
            "category_name": ("dataset_category_name", "category_name"),
            "category_id": ("dataset_category_id", "category_id"),
        }.items():
            value = _first_value(first_field, *candidates)
            if _clean_text(value):
                fallback[target] = value
    return pd.Series(fallback)


def render_dataset_fields_markdown(
    fields: pd.DataFrame,
    dataset: pd.Series,
    *,
    instrument_type: str,
    region: str,
    universe: str,
    delay: int,
    generated_at: datetime | None = None,
) -> str:
    """Render one dataset/configuration field catalog for humans and LLMs."""

    dataset_id = _clean_text(_first_value(dataset, "id", default="unknown"))
    dataset_name = _clean_text(
        _first_value(dataset, "name", default=dataset_id or "Unknown dataset")
    )
    category = _clean_text(
        _first_value(
            dataset,
            "category_name",
            "category_id",
            "category",
            default="Uncategorized",
        )
    )
    dataset_description = _clean_text(
        _first_value(dataset, "description", default="")
    )
    generated_at = generated_at or datetime.now(timezone.utc)

    lines = [
        "---",
        f"dataset_id: {json.dumps(dataset_id)}",
        f"dataset_name: {json.dumps(dataset_name)}",
        f"category: {json.dumps(category)}",
        f"instrument_type: {json.dumps(instrument_type)}",
        f"region: {json.dumps(region)}",
        f"universe: {json.dumps(universe)}",
        f"delay: {delay}",
        f"field_count: {len(fields)}",
        f"generated_at: {json.dumps(generated_at.astimezone().isoformat(timespec='seconds'))}",
        "---",
        "",
        f"# {dataset_name} (`{dataset_id}`) data fields",
        "",
        f"**Category:** {category}",
        "",
        dataset_description or "No dataset description was supplied by the BRAIN API.",
        "",
        "## Availability represented by this file",
        "",
        f"- Instrument type: `{instrument_type}`",
        f"- Region: `{region}`",
        f"- Universe: `{universe}`",
        f"- Delay: `{delay}`",
        "",
        (
            "Every field below was returned by BRAIN for this exact configuration. "
            "A field should not be assumed available in other regions, universes, "
            "instrument types, or delays unless a corresponding cached file confirms it."
        ),
        "",
        "## Dataset metrics",
        "",
        f"- Fields reported by dataset: {_format_number(_first_value(dataset, 'fieldCount'))}",
        f"- Users: {_format_number(_first_value(dataset, 'userCount'))}",
        f"- Alphas generated: {_format_number(_first_value(dataset, 'alphaCount'))}",
        f"- Coverage: {_format_coverage(_first_value(dataset, 'coverage'))}",
        f"- Value score: {_format_number(_first_value(dataset, 'valueScore'))}",
        "",
        "## LLM usage guidance",
        "",
        "- Use the exact field ID shown in code formatting when generating FASTEXPR.",
        "- Check `Field type` before choosing operators. VECTOR fields normally require "
        "a `vec_*` aggregation before scalar time-series or cross-sectional operations.",
        "- Treat adoption and value metrics as research context, not proof of alpha quality.",
        "- Do not use a field outside the configuration documented above without checking "
        "another BRAIN response.",
        "",
        "## Fields",
    ]

    if fields.empty:
        lines.extend(["", "No fields were returned for this dataset and configuration.", ""])
        return "\n".join(lines)

    sort_column = "id" if "id" in fields else fields.columns[0]
    sorted_fields = fields.sort_values(
        sort_column,
        key=lambda values: values.astype(str).str.lower(),
    )
    for _, field in sorted_fields.iterrows():
        field_id = _clean_text(_first_value(field, "id", default="unknown-field"))
        field_name = _clean_text(
            _first_value(field, "name", default=field_id)
        )
        description = _clean_text(_first_value(field, "description", default=""))
        field_type = _clean_text(_first_value(field, "type", default="Not reported"))

        heading = (
            f"### `{field_id}` — {field_name}"
            if field_name and field_name != field_id
            else f"### `{field_id}`"
        )
        lines.extend(
            [
                "",
                heading,
                "",
                description or "No field description was supplied by the BRAIN API.",
                "",
                f"- Field type: `{field_type}`",
                f"- Dataset: `{dataset_id}` ({dataset_name})",
                f"- Category: {category}",
                f"- Instrument type: `{instrument_type}`",
                f"- Region: `{region}`",
                f"- Universe: `{universe}`",
                f"- Delay: `{delay}`",
                f"- Users: {_format_number(_first_value(field, 'userCount'))}",
                f"- Alphas generated: {_format_number(_first_value(field, 'alphaCount'))}",
                f"- Coverage: {_format_coverage(_first_value(field, 'coverage'))}",
                f"- Value score: {_format_number(_first_value(field, 'valueScore'))}",
                f"- Underutilized: {_format_flag(_first_value(field, 'underutilized'))}",
            ]
        )

    lines.extend(
        [
            "",
            "## Cache notes",
            "",
            "- This file is an account-specific snapshot of the BRAIN API.",
            "- Run the helper with `--force` to refresh changing descriptions and metrics.",
            "",
        ]
    )
    return "\n".join(lines)


def get_or_fetch_dataset_fields(
    dataset_id: str,
    *,
    session: Any = None,
    instrument_type: str = "EQUITY",
    region: str = "USA",
    universe: str = "TOP3000",
    delay: int = 1,
    fields_root: Path | str | None = None,
    force: bool = False,
) -> tuple[Path, bool]:
    """Return a cached catalog or fetch, categorize, and save it.

    Returns:
        A tuple of ``(markdown_path, fetched_from_server)``.
    """

    if not dataset_id.strip():
        raise ValueError("dataset_id cannot be empty")
    if delay not in (0, 1):
        raise ValueError("delay must be 0 or 1")

    root = Path(fields_root) if fields_root is not None else default_fields_root()
    if not force:
        cached = find_cached_dataset_fields(
            dataset_id,
            instrument_type=instrument_type,
            region=region,
            universe=universe,
            delay=delay,
            fields_root=root,
        )
        if cached is not None:
            return cached, False

    import ace_lib as ace

    brain_session = session or ace.start_session()
    datasets = ace.get_datasets(
        brain_session,
        instrument_type=instrument_type,
        region=region,
        delay=delay,
        universe=universe,
        theme=None,
    )
    fields = ace.get_datafields(
        brain_session,
        instrument_type=instrument_type,
        region=region,
        delay=delay,
        universe=universe,
        dataset_id=dataset_id,
    )
    dataset = _select_dataset_metadata(datasets, fields, dataset_id)

    dataset_name = _clean_text(
        _first_value(dataset, "name", default=dataset_id)
    )
    category = _clean_text(
        _first_value(
            dataset,
            "category_name",
            "category_id",
            "category",
            default="Uncategorized",
        )
    )
    category_directory = _slug(category, "uncategorized")
    dataset_directory = (
        f"{_slug(dataset_name, 'dataset')}--{_slug(dataset_id, 'unknown-id')}"
    )
    output_path = (
        root
        / category_directory
        / dataset_directory
        / _context_filename(instrument_type, region, universe, delay)
    )
    output_path.parent.mkdir(parents=True, exist_ok=True)
    markdown = render_dataset_fields_markdown(
        fields,
        dataset,
        instrument_type=instrument_type,
        region=region,
        universe=universe,
        delay=delay,
    )
    output_path.write_text(markdown, encoding="utf-8")

    entries = _read_index(root)
    key = _cache_key(dataset_id, instrument_type, region, universe, delay)
    entries[key] = output_path.relative_to(root).as_posix()
    _write_index(root, entries)
    return output_path, True


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Cache BRAIN fields under Fields/<category>/<dataset-name>/"
    )
    parser.add_argument("dataset_id", help="BRAIN dataset ID, for example news18")
    parser.add_argument("--instrument-type", default="EQUITY")
    parser.add_argument("--region", default="USA")
    parser.add_argument("--universe", default="TOP3000")
    parser.add_argument("--delay", type=int, choices=(0, 1), default=1)
    parser.add_argument("--fields-root", type=Path, default=None)
    parser.add_argument(
        "--force",
        action="store_true",
        help="ignore the cache and refresh fields and metrics from BRAIN",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = _build_parser().parse_args(argv)
    try:
        path, fetched = get_or_fetch_dataset_fields(
            args.dataset_id,
            instrument_type=args.instrument_type,
            region=args.region,
            universe=args.universe,
            delay=args.delay,
            fields_root=args.fields_root,
            force=args.force,
        )
    except Exception as exc:
        print(f"Failed to retrieve dataset fields: {exc}")
        return 1

    status = "Fetched and saved" if fetched else "Cache hit"
    print(f"{status}: {path.resolve()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
