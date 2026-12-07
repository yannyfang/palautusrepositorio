from matchers import And, All, HasAtLeast, HasFewerThan, PlaysIn


class QueryBuilder:
    def __init__(self, matchers=()):
        self._matchers = matchers

    def plays_in(self, team):
        return QueryBuilder(self._matchers + (PlaysIn(team),))

    def has_at_least(self, value, attr):
        return QueryBuilder(self._matchers + (HasAtLeast(value, attr),))

    def has_fewer_than(self, value, attr):
        return QueryBuilder(self._matchers + (HasFewerThan(value, attr),))

    def build(self):
        if not self._matchers:
            return All()

        return And(*self._matchers)