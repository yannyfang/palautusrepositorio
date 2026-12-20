from mcp.server import MCPServer
from statistics import Statistics
from player_reader import PlayerReader
from query_builder import QueryBuilder

URL = "https://studies.cs.helsinki.fi/nhlstats/2024-25/players.txt"
stats = Statistics(PlayerReader(URL))

mcp = MCPServer("NHL-tilastot")


@mcp.tool()
def top_scorers(how_many: int) -> list[str]:
    """Return the players with the most points in the NHL 2024-25 season."""
    return [str(player) for player in stats.top_scorers(how_many)]


@mcp.tool()
def team_players(team: str) -> list[str]:
    """Return all players of one NHL team in the 2024-25 season.

    The team is given as a three-letter abbreviation, for example
    "NYR", "EDM" or "TOR".
    """
    matcher = QueryBuilder().plays_in(team).build()
    return [str(player) for player in stats.matches(matcher)]


@mcp.tool()
def query_players(
    team: str,
    min_goals: int = 0,
    min_assists: int = 0,
    max_goals: int | None = None,
) -> str:
    """Return the players of one team that match the given limits, one per line.

    Query syntax (all conditions are combined with AND):
    - team: three-letter team abbreviation, e.g. "NYR"
    - min_goals: player has at least this many goals (default 0)
    - min_assists: player has at least this many assists (default 0)
    - max_goals: player has fewer than this many goals (optional)

    Example: team="NYR", min_goals=10, max_goals=20 returns the NYR
    players with at least 10 but fewer than 20 goals.
    """
    query = (
        QueryBuilder()
        .plays_in(team)
        .has_at_least(min_goals, "goals")
        .has_at_least(min_assists, "assists")
    )
    if max_goals is not None:
        query = query.has_fewer_than(max_goals, "goals")

    players = stats.matches(query.build())
    if not players:
        return "No players found."
    return "\n".join(str(player) for player in players)


if __name__ == "__main__":
    mcp.run()