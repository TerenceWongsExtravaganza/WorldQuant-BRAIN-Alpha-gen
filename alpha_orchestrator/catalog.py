"""Structured retrieval over cached BRAIN dataset, field, and operator catalogs."""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any, Iterable, Optional

from .models import BrainConfig, DatasetRecord, FieldRecord, OperatorRecord


SETTING_FIELD_ALIASES = {
    "instrumenttype": "instrument_type",
    "instrument": "instrument_type",
    "region": "region",
    "universe": "universe",
    "delay": "delay",
    "decay": "decay",
    "neutralization": "neutralization",
    "truncation": "truncation",
    "pasteurization": "pasteurization",
    "testperiod": "test_period",
    "unithandling": "unit_handling",
    "nanhandling": "nan_handling",
    "maxtrade": "max_trade",
}


def _setting_field_name(key: str, label: str = "") -> str | None:
    for value in (key, label):
        normalized = re.sub(r"[^a-z0-9]", "", value.lower())
        if normalized in SETTING_FIELD_ALIASES:
            return SETTING_FIELD_ALIASES[normalized]
    return None


def _choice_values(value: Any) -> list[Any]:
    """Flatten choice leaves without exposing the large dependency tree."""

    choices: list[Any] = []
    if isinstance(value, list):
        for item in value:
            if isinstance(item, dict) and "value" in item:
                choices.append(item["value"])
            elif not isinstance(item, (dict, list)):
                choices.append(item)
    elif isinstance(value, dict):
        if "value" in value:
            choices.append(value["value"])
        else:
            for child in value.values():
                choices.extend(_choice_values(child))
    return list(dict.fromkeys(choices))


def _normalized_setting_constraints(
    settings_schema: dict[str, Any],
) -> dict[str, dict[str, Any]]:
    constraints: dict[str, dict[str, Any]] = {}
    for key, raw_spec in settings_schema.items():
        if not isinstance(raw_spec, dict):
            continue
        field_name = _setting_field_name(
            str(key),
            str(raw_spec.get("label", "")),
        )
        if field_name is None:
            continue
        constraint = {
            "type": raw_spec.get("type"),
            "required": raw_spec.get("required"),
            "default": raw_spec.get("default"),
        }
        choices = _choice_values(raw_spec.get("choices"))
        if choices:
            constraint["choices"] = choices
        for target, aliases in {
            "minimum": (
                "minimum",
                "min",
                "minValue",
                "min_value",
                "minimumValue",
                "minimum_value",
            ),
            "maximum": (
                "maximum",
                "max",
                "maxValue",
                "max_value",
                "maximumValue",
                "maximum_value",
            ),
            "step": ("step", "increment", "stepValue", "step_value"),
        }.items():
            for alias in aliases:
                if alias in raw_spec:
                    constraint[target] = raw_spec[alias]
                    break
        constraints[field_name] = {
            key: value
            for key, value in constraint.items()
            if value is not None
        }
    return constraints


def _number(value: str) -> Optional[float]:
    cleaned = value.split("(", 1)[0].replace(",", "").strip()
    if not cleaned or cleaned.lower() == "not reported":
        return None
    try:
        return float(cleaned)
    except ValueError:
        return None


def _frontmatter(text: str) -> tuple[dict[str, Any], str]:
    if not text.startswith("---\n"):
        return {}, text
    _, raw_header, body = text.split("---", 2)
    metadata: dict[str, Any] = {}
    for line in raw_header.strip().splitlines():
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        value = value.strip()
        try:
            metadata[key.strip()] = json.loads(value)
        except json.JSONDecodeError:
            metadata[key.strip()] = value
    return metadata, body


def parse_field_catalog(path: Path) -> tuple[DatasetRecord, list[FieldRecord]]:
    text = path.read_text(encoding="utf-8")
    metadata, body = _frontmatter(text)

    category_match = re.search(r"^\*\*Category:\*\*\s*(.+)$", body, re.MULTILINE)
    category = metadata.get("category") or (
        category_match.group(1).strip() if category_match else "Uncategorized"
    )
    description_match = re.search(
        r"^\*\*Category:\*\*.*?\n\n(.+?)\n\n## Availability",
        body,
        re.MULTILINE | re.DOTALL,
    )
    dataset_metrics: dict[str, Optional[float]] = {}
    for label, key in {
        "Fields reported by dataset": "field_count",
        "Users": "user_count",
        "Alphas generated": "alpha_count",
        "Coverage": "coverage",
        "Value score": "value_score",
    }.items():
        match = re.search(rf"^- {re.escape(label)}:\s*(.+)$", body, re.MULTILINE)
        dataset_metrics[key] = _number(match.group(1)) if match else None

    dataset = DatasetRecord(
        id=str(metadata.get("dataset_id", "")),
        name=str(metadata.get("dataset_name", metadata.get("dataset_id", ""))),
        category=str(category),
        description=description_match.group(1).strip() if description_match else "",
        **dataset_metrics,
    )

    fields: list[FieldRecord] = []
    field_pattern = re.compile(
        r"^### `([^`]+)`(?:\s+—\s+(.+))?\n\n(.*?)(?=^### `|^## Cache notes|\Z)",
        re.MULTILINE | re.DOTALL,
    )
    for match in field_pattern.finditer(body):
        field_id, field_name, block = match.groups()
        description, _, metrics_block = block.partition("\n\n- ")
        metrics_text = "- " + metrics_block if metrics_block else ""

        def metric(label: str) -> str:
            found = re.search(
                rf"^- {re.escape(label)}:\s*(.+)$",
                metrics_text,
                re.MULTILINE,
            )
            return found.group(1).strip() if found else ""

        field_type = metric("Field type").strip("`")
        fields.append(
            FieldRecord(
                id=field_id,
                name=(field_name or "").strip(),
                description=description.strip(),
                type=field_type or "UNKNOWN",
                dataset_id=dataset.id,
                dataset_name=dataset.name,
                category=dataset.category,
                instrument_type=str(metadata.get("instrument_type", "EQUITY")),
                region=str(metadata.get("region", "")),
                universe=str(metadata.get("universe", "")),
                delay=int(metadata.get("delay", 1)),
                user_count=_number(metric("Users")),
                alpha_count=_number(metric("Alphas generated")),
                coverage=_number(metric("Coverage")),
                value_score=_number(metric("Value score")),
                underutilized={"yes": True, "no": False}.get(metric("Underutilized")),
                source_file=str(path),
            )
        )
    return dataset, fields


def parse_operator_catalog(path: Path) -> list[OperatorRecord]:
    text = path.read_text(encoding="utf-8")
    records: list[OperatorRecord] = []
    category = ""
    chunks = re.split(r"(?=^## |^### `)", text, flags=re.MULTILINE)
    for chunk in chunks:
        if chunk.startswith("## ") and not chunk.startswith("### "):
            heading = chunk.splitlines()[0].removeprefix("## ").strip()
            if heading not in {
                "How an LLM should use this reference",
                "Scope meanings",
                "Category guide",
                "Contents",
                "Generation notes",
            }:
                category = heading
            continue
        if not chunk.startswith("### `"):
            continue
        name_match = re.match(r"### `([^`]+)`", chunk)
        if not name_match:
            continue
        name = name_match.group(1)
        syntax_match = re.search(
            r"\*\*Syntax\*\*\s*```text\n(.*?)\n```",
            chunk,
            re.DOTALL,
        )
        scopes_match = re.search(r"^\*\*Scopes:\*\*\s*(.+)$", chunk, re.MULTILINE)
        level_match = re.search(
            r"^\*\*Access level:\*\*\s*(.+)$",
            chunk,
            re.MULTILINE,
        )
        description_match = re.search(
            r"\*\*What it does and why to use it\*\*\s*(.*)",
            chunk,
            re.DOTALL,
        )
        definitions = (
            [line.strip() for line in syntax_match.group(1).splitlines() if line.strip()]
            if syntax_match
            else []
        )
        scopes = (
            re.findall(r"`([^`]+)`", scopes_match.group(1))
            if scopes_match
            else []
        )
        records.append(
            OperatorRecord(
                name=name,
                category=category or "Uncategorized",
                scopes=scopes,
                definitions=definitions,
                description=(
                    description_match.group(1).strip()
                    if description_match
                    else ""
                ),
                access_level=level_match.group(1).strip() if level_match else None,
            )
        )
    return records


def _tokens(text: str) -> set[str]:
    return {
        token
        for token in re.findall(r"[a-z0-9_]+", text.lower())
        if len(token) > 2
    }


def _score(query: str, searchable: str) -> float:
    query_tokens = _tokens(query)
    if not query_tokens:
        return 0
    text = searchable.lower()
    text_tokens = _tokens(text)
    overlap = len(query_tokens & text_tokens)
    phrase_bonus = 3 if query.lower() in text else 0
    return overlap + phrase_bonus


class CatalogService:
    """Hard-filtered lexical retrieval with optional live ACE expansion."""

    def __init__(
        self,
        *,
        operators_path: Path | str = Path("brain_operators_reference.md"),
        fields_root: Path | str | None = None,
        session: Any = None,
    ) -> None:
        self.operators_path = Path(operators_path)
        if fields_root is None:
            from dataset_fields import default_fields_root

            self.fields_root = default_fields_root()
        else:
            self.fields_root = Path(fields_root)
        self.session = session
        self._operators: Optional[list[OperatorRecord]] = None
        self._datasets: Optional[list[DatasetRecord]] = None
        self._fields: Optional[list[FieldRecord]] = None
        self._live_datasets: dict[tuple[str, str, str, int], list[DatasetRecord]] = {}
        self._setting_options: dict[
            tuple[str, str, str, int],
            dict[str, Any],
        ] = {}

    @property
    def operators(self) -> list[OperatorRecord]:
        if self._operators is None:
            self._operators = parse_operator_catalog(self.operators_path)
        return self._operators

    def _load_field_cache(self) -> None:
        if self._datasets is not None and self._fields is not None:
            return
        datasets: dict[str, DatasetRecord] = {}
        fields: list[FieldRecord] = []
        if self.fields_root.is_dir():
            for path in sorted(self.fields_root.rglob("*.md")):
                dataset, file_fields = parse_field_catalog(path)
                datasets.setdefault(dataset.id, dataset)
                fields.extend(file_fields)
        self._datasets = list(datasets.values())
        self._fields = fields

    @property
    def datasets(self) -> list[DatasetRecord]:
        self._load_field_cache()
        return self._datasets or []

    @property
    def fields(self) -> list[FieldRecord]:
        self._load_field_cache()
        return self._fields or []

    def search_operators(
        self,
        query: str,
        *,
        scope: str = "REGULAR",
        categories: Optional[Iterable[str]] = None,
        limit: int = 20,
    ) -> list[OperatorRecord]:
        allowed_categories = {value.lower() for value in categories or []}
        candidates = [
            operator
            for operator in self.operators
            if scope in operator.scopes
            and (
                not allowed_categories
                or operator.category.lower() in allowed_categories
            )
        ]
        ranked = sorted(
            candidates,
            key=lambda item: (
                _score(
                    query,
                    " ".join(
                        [
                            item.name,
                            item.category,
                            item.description,
                            *item.definitions,
                        ]
                    ),
                ),
                item.name,
            ),
            reverse=True,
        )
        return ranked[:limit]

    def load_live_datasets(self, config: BrainConfig) -> list[DatasetRecord]:
        """Retrieve the account's dataset catalog once per BRAIN configuration."""

        if self.session is None:
            return []
        key = (
            config.instrument_type,
            config.region,
            config.universe,
            config.delay,
        )
        if key in self._live_datasets:
            return self._live_datasets[key]

        import ace_lib as ace

        frame = ace.get_datasets(
            self.session,
            instrument_type=config.instrument_type,
            region=config.region,
            universe=config.universe,
            delay=config.delay,
            theme=None,
        )
        records: list[DatasetRecord] = []
        for _, row in frame.iterrows():
            def value(*names: str, default: Any = None) -> Any:
                for name in names:
                    if name in row.index and row[name] is not None:
                        try:
                            if str(row[name]) != "nan":
                                return row[name]
                        except (TypeError, ValueError):
                            pass
                return default

            records.append(
                DatasetRecord(
                    id=str(value("id", default="")),
                    name=str(value("name", default=value("id", default=""))),
                    category=str(
                        value("category_name", "category_id", default="Uncategorized")
                    ),
                    description=str(value("description", default="")),
                    field_count=value("fieldCount"),
                    user_count=value("userCount"),
                    alpha_count=value("alphaCount"),
                    coverage=value("coverage"),
                    value_score=value("valueScore"),
                )
            )
        self._live_datasets[key] = records
        return records

    def get_setting_options(self, config: BrainConfig) -> dict[str, Any]:
        """Return account contexts and all constraints exposed by BRAIN."""

        if self.session is None:
            return {}
        key = (
            config.instrument_type,
            config.region,
            config.universe,
            config.delay,
        )
        if key in self._setting_options:
            return self._setting_options[key]

        import ace_lib as ace

        settings_schema = ace.get_simulation_setting_schema(self.session)
        frame = ace.get_instrument_type_region_delay(
            self.session,
            settings_options=settings_schema,
        )
        required_columns = {
            "InstrumentType",
            "Region",
            "Delay",
            "Universe",
            "Neutralization",
        }
        if frame.empty or not required_columns.issubset(frame.columns):
            self._setting_options[key] = {}
            return {}
        matching = frame[
            (frame["InstrumentType"] == config.instrument_type)
            & (frame["Region"] == config.region)
            & (frame["Delay"] == config.delay)
        ]
        universes: set[str] = set()
        neutralizations: set[str] = set()
        for _, row in matching.iterrows():
            universes.update(str(value) for value in row.get("Universe", []))
            neutralizations.update(
                str(value) for value in row.get("Neutralization", [])
            )
        contexts = []
        for _, row in frame.iterrows():
            contexts.append(
                {
                    "instrument_type": str(row["InstrumentType"]),
                    "region": str(row["Region"]),
                    "delay": int(row["Delay"]),
                    "universes": sorted(
                        str(value) for value in row.get("Universe", [])
                    ),
                    "neutralizations": sorted(
                        str(value)
                        for value in row.get("Neutralization", [])
                    ),
                }
            )
        options: dict[str, Any] = {
            "universe": sorted(universes),
            "neutralization": sorted(neutralizations),
            "contexts": contexts,
            "constraints": _normalized_setting_constraints(settings_schema),
        }
        self._setting_options[key] = options
        return options

    def search_datasets(
        self,
        query: str,
        *,
        config: BrainConfig | None = None,
        limit: int = 10,
    ) -> list[DatasetRecord]:
        candidates_by_id = {item.id: item for item in self.datasets}
        if config is not None:
            for item in self.load_live_datasets(config):
                candidates_by_id[item.id] = item
        ranked = sorted(
            candidates_by_id.values(),
            key=lambda item: (
                _score(
                    query,
                    f"{item.id} {item.name} {item.category} {item.description}",
                ),
                item.value_score or 0,
                item.name,
            ),
            reverse=True,
        )
        return ranked[:limit]

    def search_fields(
        self,
        query: str,
        *,
        config: BrainConfig,
        dataset_ids: Optional[Iterable[str]] = None,
        field_types: Optional[Iterable[str]] = None,
        limit: int = 30,
    ) -> list[FieldRecord]:
        allowed_datasets = set(dataset_ids or [])
        allowed_types = {value.upper() for value in field_types or []}
        candidates = [
            field
            for field in self.fields
            if field.instrument_type == config.instrument_type
            and field.region == config.region
            and field.universe == config.universe
            and field.delay == config.delay
            and (not allowed_datasets or field.dataset_id in allowed_datasets)
            and (not allowed_types or field.type.upper() in allowed_types)
        ]
        ranked = sorted(
            candidates,
            key=lambda item: (
                _score(
                    query,
                    f"{item.id} {item.name} {item.description} "
                    f"{item.dataset_name} {item.category}",
                ),
                item.value_score or 0,
                item.coverage or 0,
                -(item.alpha_count or 0),
            ),
            reverse=True,
        )
        return ranked[:limit]

    def ensure_dataset_fields(
        self,
        dataset_id: str,
        config: BrainConfig,
        *,
        force: bool = False,
    ) -> Path:
        from dataset_fields import get_or_fetch_dataset_fields

        path, _ = get_or_fetch_dataset_fields(
            dataset_id,
            session=self.session,
            instrument_type=config.instrument_type,
            region=config.region,
            universe=config.universe,
            delay=config.delay,
            fields_root=self.fields_root,
            force=force,
        )
        self._datasets = None
        self._fields = None
        return path
