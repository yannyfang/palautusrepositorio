# Query language

This project provides a small query language for filtering NHL players. Call
`parse(query)` to get a matcher that can be passed to `Statistics.matches`.

## Syntax

The supported grammar is:

```text
query              := or_expression
or_expression      := and_expression ("or" and_expression)*
and_expression     := condition ("and" condition)*
condition          := team_condition | numeric_condition
team_condition     := "team" "=" identifier
numeric_condition  := numeric_field numeric_operator integer
numeric_field      := "goals" | "assists" | "points"
numeric_operator   := ">=" | "<"
```

Whitespace may appear between tokens. The `and` and `or` keywords are
case-insensitive. Parentheses and a query-language `not` operator are not
currently supported.

### Supported operators

| Operator | Meaning | Supported condition |
| --- | --- | --- |
| `=` | Exact team match | `team = NYR` |
| `>=` | At least the given number | `goals >= 10`, `assists >= 10`, `points >= 50` |
| `<` | Fewer than the given number | `goals < 20`, `assists < 10`, `points < 50` |
| `and` | Both conditions/groups must match | `team = NYR and goals >= 10` |
| `or` | Either condition/group may match | `team = PHI or team = EDM` |

`team` is the only supported field for `=`. Numeric comparisons accept the
`goals`, `assists`, and `points` fields. Unsupported field/operator/value
combinations raise `QueryBuildError`; malformed query syntax raises
`QuerySyntaxError`.

## Examples

Build a matcher for New York Rangers players with 10–19 goals:

```python
from query_language import parse

matcher = parse("team = NYR and goals >= 10 and goals < 20")
```

`and` binds more strongly than `or`. This query matches either players who meet
all three PHI conditions, or EDM players with at least 50 points:

```python
matcher = parse(
    "team = PHI and assists >= 10 and goals < 10 "
    "or team = EDM and points >= 50"
)
```

The returned matcher can be used directly with the statistics interface:

```python
matching_players = stats.matches(matcher)
```

## Implementation structure

- `src/query_language.py` tokenizes and parses query text, represents the
  expression as an AST, and builds the final matcher.
- `src/query_builder.py` provides the `QueryBuilder` API used to combine
  conditions.
- `src/matchers.py` contains the matcher implementations. Query-language code
  delegates matching behavior to these existing classes.
- `tests/test_query_language.py` tests parsing, supported conditions, matcher
  construction, and operator precedence.

The main entry points are:

- `parse_expression(query)` parses the text and returns an AST.
- `build_expression_matcher(expression)` converts an AST to a matcher.
- `parse(query)` performs both steps and returns a matcher ready for
  `Statistics.matches`.

The AST uses `Condition` nodes for individual comparisons and
`AndExpression`/`OrExpression` nodes for logical combinations. In the current
grammar, an AND expression contains conditions, while an OR expression
contains conditions and/or AND groups.

## Parser

The tokenizer recognizes comparison operators, integer values, identifiers,
and the logical keywords. The recursive-descent parser uses separate methods
for OR, AND, and individual conditions:

1. `_parse_or` reads one or more AND expressions.
2. `_parse_and` reads one or more conditions.
3. `_parse_condition` reads a field, comparison operator, and value.

Because `_parse_or` reads AND expressions, and each AND expression is parsed
before the parser continues to the next `or`, `and` has higher precedence.
For example:

```text
team = PHI and assists >= 10 or team = EDM
```

becomes:

```text
(team = PHI and assists >= 10) or (team = EDM)
```

### Parser flow

```mermaid
flowchart TD
    Q["Query text"] --> T["_tokenize"]
    T --> P["_Parser.parse"]
    P --> O["_parse_or"]
    O --> A["_parse_and"]
    A --> C["_parse_condition"]
    C --> AST["Condition nodes"]
    A --> AAST["AndExpression node"]
    O --> OAST["OrExpression node"]
    AST --> RESULT["Expression AST"]
    AAST --> RESULT
    OAST --> RESULT
```

## QueryBuilder usage

Each condition is translated to an existing `QueryBuilder` method:

| Query condition | Builder call |
| --- | --- |
| `team = NYR` | `builder.plays_in("NYR")` |
| `goals >= 10` | `builder.has_at_least(10, "goals")` |
| `goals < 20` | `builder.has_fewer_than(20, "goals")` |

For an AND group, the builder methods are chained and `build()` creates the
matcher for the group. For an OR expression, each alternative is first built
as its own `QueryBuilder`; `QueryBuilder.one_of(*builders)` combines those
alternatives. The returned matcher is then used through its `.test(player)`
method. No matcher logic is reimplemented by the parser.

### System structure

```mermaid
flowchart LR
    USER["Caller"] --> PARSE["parse(query)"]
    PARSE --> PARSER["parse_expression"]
    PARSER --> AST["Condition / AndExpression / OrExpression"]
    AST --> BUILD["build_expression_matcher"]
    BUILD --> QBUILDER["QueryBuilder chain"]
    QBUILDER --> ONEOF["one_of(branch builders) for OR"]
    QBUILDER --> MATCHERS["Existing matchers"]
    ONEOF --> MATCHERS
    MATCHERS --> RESULT["Matcher"]
    RESULT --> STATS["Statistics.matches"]
    STATS --> PLAYER["Player results"]
```

Run the unit tests with:

```text
python -m unittest discover -s tests -v
```
