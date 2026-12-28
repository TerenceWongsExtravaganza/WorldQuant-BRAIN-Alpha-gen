"""Deterministic FASTEXPR compilation and structural validation."""

from __future__ import annotations

import hashlib
import json
import re
from dataclasses import dataclass
from typing import Optional

from .models import (
    AlphaCandidate,
    BrainConfig,
    CompiledCandidate,
    ExpressionNode,
    FieldRecord,
    OperatorRecord,
    SimulationPolicy,
)
from .operator_spec import OperatorSpec, Parameter, operator_spec


BUILTIN_FIELDS = {
    "market",
    "country",
    "sector",
    "industry",
    "subindustry",
}
SAFE_IDENTIFIER = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*$")
SCALAR_IDENTITY_VECTOR_REDUCERS = {
    "vec_avg",
    "vec_max",
    "vec_min",
    "vec_sum",
}
# Arithmetic and selection on groups still give a group.
GROUP_PRESERVING = {"add", "subtract", "multiply", "if_else"}


class ExpressionValidationError(ValueError):
    """Raised when an LLM-produced expression violates deterministic rules."""


@dataclass
class _NodeResult:
    text: str
    value_type: str
    depth: int
    node_count: int
    fields: set[str]
    operators: set[str]


class FastExprCompiler:
    def __init__(
        self,
        *,
        operators: list[OperatorRecord],
        fields: list[FieldRecord],
        policy: Optional[SimulationPolicy] = None,
    ) -> None:
        self.operator_map = {operator.name: operator for operator in operators}
        self.field_map = {field.id: field for field in fields}
        # One dataset can be cached for several universes or regions.
        self.scoped_fields = {
            (field.id, field.instrument_type, field.region, field.universe, field.delay): field
            for field in fields
        }
        self.policy = policy or SimulationPolicy()

    def _field(self, field_id: str, settings: BrainConfig) -> Optional[FieldRecord]:
        """The record for these settings, else any record with that ID."""

        scope = (
            settings.instrument_type,
            settings.region,
            settings.universe,
            settings.delay,
        )
        return self.scoped_fields.get(
            (field_id, *scope), self.field_map.get(field_id)
        )

    def repair_redundant_vector_reducers(
        self,
        candidate: AlphaCandidate,
    ) -> tuple[AlphaCandidate, list[str]]:
        """Fix vector reducers: add vec_avg around raw VECTOR inputs to
        scalar operators, and remove identity-like reducers applied directly
        to scalar fields."""

        repairs: list[str] = []

        def repair(node: ExpressionNode) -> ExpressionNode:
            repaired_arguments = [repair(argument) for argument in node.arguments]
            repaired_node = node.model_copy(
                deep=True,
                update={"arguments": repaired_arguments},
            )
            if (
                repaired_node.kind == "operator"
                and repaired_node.operator
                and not repaired_node.operator.startswith("vec_")
                and "vec_avg" in self.operator_map
            ):
                wrapped = []
                for argument in repaired_arguments:
                    field = (
                        self.field_map.get(argument.field_id or "")
                        if argument.kind == "field"
                        else None
                    )
                    if field is not None and field.type.upper() == "VECTOR":
                        repairs.append(
                            f"added vec_avg around VECTOR field "
                            f"{argument.field_id} inside "
                            f"{repaired_node.operator}"
                        )
                        argument = ExpressionNode(
                            kind="operator",
                            operator="vec_avg",
                            arguments=[argument],
                        )
                    wrapped.append(argument)
                repaired_node = repaired_node.model_copy(
                    update={"arguments": wrapped}
                )
            if (
                repaired_node.kind == "operator"
                and repaired_node.operator in SCALAR_IDENTITY_VECTOR_REDUCERS
                and len(repaired_arguments) == 1
                and repaired_arguments[0].kind == "field"
            ):
                field_id = repaired_arguments[0].field_id or ""
                field = self.field_map.get(field_id)
                if field is not None and field.type.upper() != "VECTOR":
                    repairs.append(
                        f"removed {repaired_node.operator} around "
                        f"{field.type.upper()} field {field_id}"
                    )
                    return repaired_arguments[0]
            return repaired_node

        expression = repair(candidate.expression)
        if not repairs:
            return candidate, []
        return candidate.model_copy(
            deep=True,
            update={"expression": expression},
        ), repairs

    def compile(self, candidate: AlphaCandidate) -> CompiledCandidate:
        result = self._compile_node(candidate.expression, candidate)
        if result.depth > self.policy.max_expression_depth:
            raise ExpressionValidationError(
                f"expression depth {result.depth} exceeds "
                f"{self.policy.max_expression_depth}"
            )
        if result.node_count > self.policy.max_expression_nodes:
            raise ExpressionValidationError(
                f"expression has {result.node_count} nodes; maximum is "
                f"{self.policy.max_expression_nodes}"
            )
        payload = {
            "expression": result.text,
            "settings": candidate.settings.model_dump(mode="json"),
        }
        expression_hash = hashlib.sha256(
            json.dumps(payload, sort_keys=True).encode("utf-8")
        ).hexdigest()
        field_records = [
            self._field(field_id, candidate.settings)
            for field_id in sorted(result.fields)
            if field_id in self.field_map
        ]
        user_counts = [
            record.user_count
            for record in field_records
            if record.user_count is not None
        ]
        alpha_counts = [
            record.alpha_count
            for record in field_records
            if record.alpha_count is not None
        ]
        return CompiledCandidate(
            candidate=candidate,
            fastexpr=result.text,
            expression_hash=expression_hash,
            depth=result.depth,
            node_count=result.node_count,
            dataset_ids=sorted({record.dataset_id for record in field_records}),
            field_ids=sorted(result.fields),
            operator_names=sorted(result.operators),
            average_field_user_count=(
                sum(user_counts) / len(user_counts) if user_counts else None
            ),
            average_field_alpha_count=(
                sum(alpha_counts) / len(alpha_counts) if alpha_counts else None
            ),
        )

    def _compile_node(
        self,
        node: ExpressionNode,
        candidate: AlphaCandidate,
    ) -> _NodeResult:
        if node.kind == "literal":
            value = node.literal
            if isinstance(value, bool):
                text = str(value).lower()
            elif isinstance(value, str) and value.strip().lower() in BUILTIN_FIELDS:
                # BRAIN takes group names as bare identifiers, not strings.
                text = value.strip().lower()
                return _NodeResult(text, "GROUP", 1, 1, set(), set())
            elif isinstance(value, str):
                text = json.dumps(value)
            else:
                text = str(value)
            return _NodeResult(text, "SCALAR", 1, 1, set(), set())

        if node.kind == "field":
            field_id = node.field_id or ""
            if not SAFE_IDENTIFIER.fullmatch(field_id):
                raise ExpressionValidationError(f"unsafe field identifier: {field_id!r}")
            if field_id in BUILTIN_FIELDS:
                return _NodeResult(field_id, "GROUP", 1, 1, {field_id}, set())
            field = self._field(field_id, candidate.settings)
            if field is None:
                raise ExpressionValidationError(
                    f"field {field_id!r} is not present in the retrieved catalog"
                )
            settings = candidate.settings
            actual = (
                field.instrument_type,
                field.region,
                field.universe,
                field.delay,
            )
            expected = (
                settings.instrument_type,
                settings.region,
                settings.universe,
                settings.delay,
            )
            if actual != expected:
                raise ExpressionValidationError(
                    f"field {field_id!r} is available for {actual}, not {expected}"
                )
            return _NodeResult(
                field_id,
                field.type.upper(),
                1,
                1,
                {field_id},
                set(),
            )

        operator_name = node.operator or ""
        if not SAFE_IDENTIFIER.fullmatch(operator_name):
            raise ExpressionValidationError(
                f"unsafe operator identifier: {operator_name!r}"
            )
        operator = self.operator_map.get(operator_name)
        if operator is None:
            raise ExpressionValidationError(
                f"operator {operator_name!r} is not available"
            )
        if "REGULAR" not in operator.scopes:
            raise ExpressionValidationError(
                f"operator {operator_name!r} is not available in REGULAR scope"
            )

        children = [self._compile_node(child, candidate) for child in node.arguments]
        slots = self._match_arguments(operator, node.arguments, children)
        rendered = []
        for slot, argument, child in zip(slots, node.arguments, children):
            text = child.text if slot is None else self._render(slot, argument, child)
            rendered.append(
                f"{slot.name}={text}" if slot is not None and slot.keyword else text
            )
        spec = operator_spec(operator)
        output_type = spec.output if spec else "MATRIX"
        if operator_name in GROUP_PRESERVING and any(
            child.value_type == "GROUP" for child in children
        ):
            output_type = "GROUP"
        text = f"{operator_name}({', '.join(rendered)})"
        return _NodeResult(
            text=text,
            value_type=output_type,
            depth=1 + max((child.depth for child in children), default=0),
            node_count=1 + sum(child.node_count for child in children),
            fields=set().union(*(child.fields for child in children)),
            operators={operator_name}.union(
                *(child.operators for child in children)
            ),
        )

    @staticmethod
    def _match_arguments(
        operator: OperatorRecord,
        arguments: list[ExpressionNode],
        children: list[_NodeResult],
    ) -> list[Parameter | None]:
        """Pair each argument with its parameter, rejecting wrong ones.

        BRAIN spends a simulation slot on finding these mistakes, so they are
        caught here using the operator's typed spec.
        """

        name = operator.name
        spec = operator_spec(operator)
        if spec is None:
            if not arguments:
                raise ExpressionValidationError(f"operator {name!r} requires arguments")
            slots: list[Parameter | None] = [None] * len(arguments)
        else:
            slots = _assign_slots(spec, arguments)
        raw_vectors = [
            child.text
            for slot, child in zip(slots, children)
            if child.value_type == "VECTOR"
            and (slot is None or slot.kind != "vector")
        ]
        if raw_vectors:
            raise ExpressionValidationError(
                f"{name} cannot consume raw VECTOR fields: " + ", ".join(raw_vectors)
            )
        for index, (slot, argument, child) in enumerate(
            zip(slots, arguments, children)
        ):
            if slot is None:
                continue
            problem = _argument_problem(operator, slot, index, argument, child)
            if problem:
                raise ExpressionValidationError(
                    f"{name}: {problem}. Expected {spec.signature}"
                )
        return slots

    @staticmethod
    def _render(slot: Parameter, argument: ExpressionNode, child: _NodeResult) -> str:
        if slot.kind == "flag":
            return str(argument.literal).lower()
        if slot.kind == "window":
            return str(int(argument.literal))
        if slot.kind == "text" and not slot.quoted:
            return str(argument.literal)
        return child.text


def _is_number(argument: ExpressionNode) -> bool:
    return (
        argument.kind == "literal"
        and isinstance(argument.literal, (int, float))
        and not isinstance(argument.literal, bool)
    )


def _is_flag(argument: ExpressionNode) -> bool:
    return argument.kind == "literal" and str(argument.literal).lower() in {
        "true",
        "false",
    }


def _assign_slots(
    spec: OperatorSpec, arguments: list[ExpressionNode]
) -> list[Parameter]:
    actual = len(arguments)
    required = spec.required_count
    maximum = None if spec.variadic else len(spec.parameters)
    if actual < required or (maximum is not None and actual > maximum):
        expected = (
            f"at least {required}" if maximum is None else f"{required}..{maximum}"
        )
        raise ExpressionValidationError(
            f"{spec.name} received {actual} arguments; expected {expected}: "
            f"{spec.signature}"
        )
    if not spec.variadic:
        return list(spec.parameters[:actual])
    # Repeated inputs come first; an option such as filter=true closes the list.
    inputs = [parameter for parameter in spec.parameters if parameter.required]
    options = [parameter for parameter in spec.parameters if not parameter.required]
    trailing = options[:1] if options and _is_flag(arguments[-1]) else []
    data_count = actual - len(trailing)
    if data_count < required:
        raise ExpressionValidationError(
            f"{spec.name} needs at least {required} inputs: {spec.signature}"
        )
    return [inputs[min(i, len(inputs) - 1)] for i in range(data_count)] + trailing


def _argument_problem(
    operator: OperatorRecord,
    slot: Parameter,
    index: int,
    argument: ExpressionNode,
    child: _NodeResult,
) -> str | None:
    label = f"{slot.name!r} (argument {index + 1})"
    category = (operator.category or "").lower()
    is_literal = argument.kind == "literal"
    if slot.kind == "vector":
        if child.value_type != "VECTOR":
            return f"{operator.name} requires a VECTOR as its first argument"
    elif slot.kind == "group":
        if child.value_type != "GROUP":
            return f"{label} must be a group such as subindustry, not {child.text}"
    elif slot.kind == "window":
        if not _is_number(argument) or argument.literal != int(argument.literal):
            return f"{label} must be a whole number such as a window length"
        if argument.literal < 1:
            return f"{label} must be 1 or more"
    elif slot.kind == "number":
        if not is_literal:
            return f"option {label} must be a constant, not an expression"
        if not _is_number(argument):
            return f"option {label} must be a number"
    elif slot.kind == "flag":
        if not _is_flag(argument):
            return f"option {label} must be true or false"
    elif slot.kind == "text":
        if not is_literal or not isinstance(argument.literal, str):
            return f"option {label} must be a fixed word or text"
        if slot.choices and argument.literal not in slot.choices:
            return f"option {label} must be one of {', '.join(slot.choices)}"
    elif slot.kind == "data":
        if is_literal and isinstance(argument.literal, (bool, str)) and (
            child.value_type != "GROUP"
        ):
            return f"{label} must be data, not {child.text}"
        if child.value_type == "GROUP" and category not in {"arithmetic", "logical"}:
            return f"{label} must be data, not the group {child.text}"
        if (
            index == 0
            and _is_number(argument)
            and category in {"time series", "cross sectional", "transformational"}
        ):
            return (
                f"the first argument must be data or an expression, not the "
                f"number {argument.literal!r}; check the argument order"
            )
    return None
