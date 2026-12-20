import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from player import Player
from query_builder import QueryBuilder
from query_language import (
    AndExpression,
    Condition,
    OrExpression,
    QueryBuildError,
    QuerySyntaxError,
    build_and_matcher,
    build_condition_matcher,
    build_or_matcher,
    parse,
    parse_expression,
)


class QueryParserTests(unittest.TestCase):
    def test_parses_single_conditions(self):
        self.assertEqual(
            parse_expression("team = NYR"),
            Condition("team", "=", "NYR"),
        )
        self.assertEqual(
            parse_expression("goals >= 10"),
            Condition("goals", ">=", 10),
        )

    def test_parses_and_expression(self):
        self.assertEqual(
            parse_expression("team = NYR and goals >= 10 and goals < 20"),
            AndExpression(
                (
                    Condition("team", "=", "NYR"),
                    Condition("goals", ">=", 10),
                    Condition("goals", "<", 20),
                )
            ),
        )

    def test_and_binds_more_tightly_than_or(self):
        self.assertEqual(
            parse_expression(
                "team = PHI and assists >= 10 and goals < 10 "
                "or team = EDM and points >= 50"
            ),
            OrExpression(
                (
                    AndExpression(
                        (
                            Condition("team", "=", "PHI"),
                            Condition("assists", ">=", 10),
                            Condition("goals", "<", 10),
                        )
                    ),
                    AndExpression(
                        (
                            Condition("team", "=", "EDM"),
                            Condition("points", ">=", 50),
                        )
                    ),
                )
            ),
        )

    def test_rejects_malformed_queries(self):
        malformed_queries = (
            "",
            "team =",
            "team = NYR and",
            "or team = NYR",
            "team = NYR xor goals >= 2",
            "team = NYR =",
            "goals > 10",
        )

        for query in malformed_queries:
            with self.subTest(query=query):
                with self.assertRaises(QuerySyntaxError):
                    parse_expression(query)

    def test_builds_matchers_for_individual_conditions(self):
        player = Player("Player", "NYR", 10, 40)

        self.assertTrue(
            build_condition_matcher(parse_expression("team = NYR")).test(player)
        )
        self.assertFalse(
            build_condition_matcher(parse_expression("team = PHI")).test(player)
        )
        self.assertTrue(
            build_condition_matcher(parse_expression("goals >= 10")).test(player)
        )
        self.assertFalse(
            build_condition_matcher(parse_expression("goals >= 11")).test(player)
        )
        self.assertTrue(
            build_condition_matcher(parse_expression("goals < 20")).test(player)
        )
        self.assertTrue(
            build_condition_matcher(parse_expression("points >= 50")).test(player)
        )

    def test_rejects_unsupported_condition_combinations(self):
        unsupported_conditions = (
            Condition("goals", "=", 10),
            Condition("team", ">=", 10),
            Condition("name", ">=", 10),
            Condition("team", "=", 10),
        )

        for condition in unsupported_conditions:
            with self.subTest(condition=condition):
                with self.assertRaises(QueryBuildError):
                    build_condition_matcher(condition)

    def test_builds_and_matcher_like_query_builder_chain(self):
        expression = parse_expression(
            "team = NYR and goals >= 10 and goals < 20"
        )
        self.assertIsInstance(expression, AndExpression)
        matcher = build_and_matcher(expression)
        chained_matcher = (
            QueryBuilder()
            .plays_in("NYR")
            .has_at_least(10, "goals")
            .has_fewer_than(20, "goals")
            .build()
        )
        players = (
            Player("Within range", "NYR", 15, 20),
            Player("Wrong team", "PHI", 15, 20),
            Player("Below range", "NYR", 9, 20),
            Player("At upper bound", "NYR", 20, 20),
        )

        for player in players:
            with self.subTest(player=player.name):
                self.assertEqual(matcher.test(player), chained_matcher.test(player))

        self.assertTrue(matcher.test(players[0]))
        for player in players[1:]:
            self.assertFalse(matcher.test(player))

    def test_builds_or_matcher_with_and_precedence(self):
        expression = parse_expression(
            "team = PHI and assists >= 10 and goals < 10 "
            "or team = EDM and points >= 50"
        )
        self.assertIsInstance(expression, OrExpression)
        matcher = build_or_matcher(expression)
        players = (
            Player("PHI branch", "PHI", 5, 12),
            Player("EDM branch", "EDM", 30, 20),
            Player("PHI assists too low", "PHI", 5, 9),
            Player("PHI goals too high", "PHI", 10, 12),
            Player("EDM points too low", "EDM", 30, 19),
            Player("Neither branch", "NYR", 30, 20),
        )
        expected = (True, True, False, False, False, False)

        self.assertEqual(
            tuple(matcher.test(player) for player in players),
            expected,
        )

    def test_parse_returns_matcher_for_both_supported_examples(self):
        and_matcher = parse("team = NYR and goals >= 10 and goals < 20")
        or_matcher = parse(
            "team = PHI and assists >= 10 and goals < 10 "
            "or team = EDM and points >= 50"
        )

        self.assertTrue(and_matcher.test(Player("NYR", "NYR", 15, 5)))
        self.assertFalse(and_matcher.test(Player("NYR outside", "NYR", 20, 5)))
        self.assertTrue(or_matcher.test(Player("PHI", "PHI", 5, 12)))
        self.assertTrue(or_matcher.test(Player("EDM", "EDM", 30, 20)))
        self.assertFalse(or_matcher.test(Player("Other", "NYR", 30, 20)))


if __name__ == "__main__":
    unittest.main()
