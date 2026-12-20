from __future__ import annotations

import re
from dataclasses import dataclass
from typing import TypeAlias

from query_builder import QueryBuilder


@dataclass(frozen=True)
class Condition:
    field: str
    operator: str
    value: str | int


@dataclass(frozen=True)
class AndExpression:
    operands: tuple[Expression, ...]


@dataclass(frozen=True)
class OrExpression:
    operands: tuple[Expression, ...]


Expression: TypeAlias = Condition | AndExpression | OrExpression


class QuerySyntaxError(ValueError):
    pass


class QueryBuildError(ValueError):
    pass


@dataclass(frozen=True)
class _Token:
    kind: str
    value: str
    position: int


_TOKEN_PATTERN = re.compile(
    r"(?P<operator>>=|=|<)"
    r"|(?P<integer>\d+)"
    r"|(?P<identifier>[A-Za-z_][A-Za-z0-9_]*)"
)


def _tokenize(query: str) -> list[_Token]:
    tokens = []
    position = 0

    while position < len(query):
        if query[position].isspace():
            position += 1
            continue

        match = _TOKEN_PATTERN.match(query, position)
        if match is None:
            raise QuerySyntaxError(
                f"Unexpected character {query[position]!r} at position {position}"
            )

        kind = match.lastgroup
        value = match.group()
        if kind == "identifier" and value.lower() in {"and", "or"}:
            kind = value.upper()

        tokens.append(_Token(kind, value, position))
        position = match.end()

    tokens.append(_Token("EOF", "", len(query)))
    return tokens


class _Parser:
    def __init__(self, tokens: list[_Token]):
        self._tokens = tokens
        self._index = 0

    def parse(self) -> Expression:
        if self._peek().kind == "EOF":
            raise QuerySyntaxError("Query cannot be empty")

        expression = self._parse_or()
        token = self._peek()
        if token.kind != "EOF":
            raise QuerySyntaxError(
                f"Unexpected token {token.value!r} at position {token.position}"
            )

        return expression

    def _parse_or(self) -> Expression:
        operands = [self._parse_and()]
        while self._match("OR"):
            operands.append(self._parse_and())

        if len(operands) == 1:
            return operands[0]
        return OrExpression(tuple(operands))

    def _parse_and(self) -> Expression:
        operands = [self._parse_condition()]
        while self._match("AND"):
            operands.append(self._parse_condition())

        if len(operands) == 1:
            return operands[0]
        return AndExpression(tuple(operands))

    def _parse_condition(self) -> Condition:
        field = self._expect("identifier", "a field name")
        operator = self._expect("operator", "a comparison operator")
        value = self._peek()
        if value.kind not in {"identifier", "integer"}:
            raise QuerySyntaxError(
                f"Expected a value at position {value.position}"
            )
        self._index += 1

        parsed_value: str | int = value.value
        if value.kind == "integer":
            parsed_value = int(value.value)

        return Condition(field.value, operator.value, parsed_value)

    def _expect(self, kind: str, expected: str) -> _Token:
        token = self._peek()
        if token.kind != kind:
            raise QuerySyntaxError(
                f"Expected {expected} at position {token.position}"
            )
        self._index += 1
        return token

    def _match(self, kind: str) -> bool:
        if self._peek().kind != kind:
            return False
        self._index += 1
        return True

    def _peek(self) -> _Token:
        return self._tokens[self._index]


def parse_expression(query: str) -> Expression:
    return _Parser(_tokenize(query)).parse()


def _append_condition(builder: QueryBuilder, condition: Condition) -> QueryBuilder:
    if (
        condition.field == "team"
        and condition.operator == "="
        and isinstance(condition.value, str)
    ):
        return builder.plays_in(condition.value)

    if (
        condition.field in {"goals", "assists", "points"}
        and isinstance(condition.value, int)
        and not isinstance(condition.value, bool)
    ):
        if condition.operator == ">=":
            return builder.has_at_least(condition.value, condition.field)
        if condition.operator == "<":
            return builder.has_fewer_than(condition.value, condition.field)

    raise QueryBuildError(
        f"Unsupported condition: "
        f"{condition.field} {condition.operator} {condition.value!r}"
    )


def build_condition_matcher(condition: Condition):
    return _append_condition(QueryBuilder(), condition).build()


def _build_and_builder(expression: AndExpression) -> QueryBuilder:
    if not isinstance(expression, AndExpression):
        raise QueryBuildError("Expected an AND expression")

    builder = QueryBuilder()

    for operand in expression.operands:
        if not isinstance(operand, Condition):
            raise QueryBuildError(
                "AND matcher construction currently supports conditions only"
            )
        builder = _append_condition(builder, operand)

    return builder


def build_and_matcher(expression: AndExpression):
    return _build_and_builder(expression).build()


def build_or_matcher(expression: OrExpression):
    if not isinstance(expression, OrExpression):
        raise QueryBuildError("Expected an OR expression")

    builders = []
    for operand in expression.operands:
        if isinstance(operand, Condition):
            builders.append(_append_condition(QueryBuilder(), operand))
        elif isinstance(operand, AndExpression):
            builders.append(_build_and_builder(operand))
        else:
            raise QueryBuildError(
                "OR matcher construction supports conditions and AND groups only"
            )

    return QueryBuilder().one_of(*builders).build()


def build_expression_matcher(expression: Expression):
    if isinstance(expression, Condition):
        return build_condition_matcher(expression)
    if isinstance(expression, AndExpression):
        return build_and_matcher(expression)
    if isinstance(expression, OrExpression):
        return build_or_matcher(expression)

    raise QueryBuildError(f"Unsupported expression: {expression!r}")


def parse(query: str):
    return build_expression_matcher(parse_expression(query))
