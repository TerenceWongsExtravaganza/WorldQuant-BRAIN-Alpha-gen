"""Deterministic FASTEXPR compilation and structural validation."""

from __future__ import annotations

import hashlib
import json
import re
from dataclasses import dataclass
from typing import Optional

from .models import (
    AlphaCandidate,
    CompiledCandidate,
    ExpressionNode,
    FieldRecord,
    OperatorRecord,
    SimulationPolicy,
)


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
        self.policy = policy or SimulationPolicy()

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
            self.field_map[field_id]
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
            field = self.field_map.get(field_id)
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
        self._validate_argument_count(operator, len(children))
        self._validate_argument_kinds(operator, node.arguments)
        if operator_name.startswith("vec_"):
            if not children or children[0].value_type != "VECTOR":
                raise ExpressionValidationError(
                    f"{operator_name} requires a VECTOR as its first argument"
                )
            output_type = "MATRIX"
        else:
            vector_arguments = [
                child.text for child in children if child.value_type == "VECTOR"
            ]
            if vector_arguments:
                raise ExpressionValidationError(
                    f"{operator_name} cannot consume raw VECTOR fields: "
                    + ", ".join(vector_arguments)
                )
            output_type = "MATRIX"

        names = self._keyword_parameter_names(operator)
        rendered = [
            (
                f"{names[index]}={child.text}"
                if index < len(names) and names[index]
                else child.text
            )
            for index, child in enumerate(children)
        ]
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
    def _signature_parameters(operator: OperatorRecord) -> list[str] | None:
        if not operator.definitions:
            return None
        match = re.search(
            rf"\b{re.escape(operator.name)}\s*\((.*?)\)",
            operator.definitions[0],
        )
        if not match:
            return None
        return [part.strip() for part in match.group(1).split(",") if part.strip()]

    @classmethod
    def _keyword_parameter_names(cls, operator: OperatorRecord) -> list[str | None]:
        """Name of each parameter BRAIN expects as ``name=value``, else None.

        BRAIN rejects optional parameters passed positionally, for example
        ``winsorize(x, 4)``; it needs ``winsorize(x, std=4)``.
        """

        parameters = cls._signature_parameters(operator)
        if not parameters or any(".." in part for part in parameters):
            return []
        names: list[str | None] = []
        for part in parameters:
            if "=" in part:
                name = part.split("=", 1)[0].strip()
                names.append(name if SAFE_IDENTIFIER.fullmatch(name) else None)
            else:
                names.append(None)
        return names

    @classmethod
    def _validate_argument_kinds(
        cls,
        operator: OperatorRecord,
        arguments: list[ExpressionNode],
    ) -> None:
        """Reject arguments of the wrong kind before BRAIN sees them.

        Window lengths such as ``d`` and every named option must be plain
        numbers or constants, a data input ``x`` must not be a number (which
        catches swapped arguments like ``winsorize(4, std=rank(...))``), and
        a group must not be a number.
        """

        parameters = cls._signature_parameters(operator)
        if not parameters or any(".." in part for part in parameters):
            return
        for index, (part, argument) in enumerate(zip(parameters, arguments)):
            name = part.split("=", 1)[0].strip()
            is_literal = argument.kind == "literal"
            is_number = is_literal and isinstance(
                argument.literal, (int, float)
            ) and not isinstance(argument.literal, bool)
            if "=" in part and not is_literal:
                raise ExpressionValidationError(
                    f"{operator.name}: option {name!r} must be a constant, "
                    "not an expression"
                )
            if name in {"d", "k"} and not is_number:
                raise ExpressionValidationError(
                    f"{operator.name}: {name!r} (argument {index + 1}) must "
                    "be a number such as a window length"
                )
            if (
                index == 0
                and name == "x"
                and is_number
                and (operator.category or "").lower() != "arithmetic"
            ):
                raise ExpressionValidationError(
                    f"{operator.name}: the first argument must be data or an "
                    f"expression, not the number {argument.literal!r}; check "
                    "the argument order"
                )
            if name == "group" and is_number:
                raise ExpressionValidationError(
                    f"{operator.name}: 'group' must be a group such as "
                    "subindustry, not a number"
                )

    @staticmethod
    def _validate_argument_count(operator: OperatorRecord, actual: int) -> None:
        if not operator.definitions:
            if actual == 0:
                raise ExpressionValidationError(
                    f"operator {operator.name!r} requires arguments"
                )
            return
        definition = operator.definitions[0]
        match = re.search(rf"\b{re.escape(operator.name)}\s*\((.*?)\)", definition)
        if not match:
            return
        raw_parameters = [part.strip() for part in match.group(1).split(",")]
        raw_parameters = [part for part in raw_parameters if part]
        # Signatures mark repeatable inputs with "..." or "..", sometimes
        # without a comma ("min(x, y ..)"), so "y .." still counts as an input.
        variadic = any(".." in part for part in raw_parameters)
        required = sum(
            1
            for part in raw_parameters
            if "=" not in part and part.replace(".", "").strip()
        )
        maximum = None if variadic else len(raw_parameters)
        if actual < required or (maximum is not None and actual > maximum):
            expected = (
                f"at least {required}"
                if maximum is None
                else f"{required}..{maximum}"
            )
            raise ExpressionValidationError(
                f"{operator.name} received {actual} arguments; expected {expected} "
                f"from {definition!r}"
            )
