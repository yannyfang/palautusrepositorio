from statistics import Statistics
from player_reader import PlayerReader
from matchers import And, Or, Not, All, HasAtLeast, HasFewerThan, PlaysIn


def main():
    url = "https://studies.cs.helsinki.fi/nhlstats/2024-25/players.txt"
    reader = PlayerReader(url)
    stats = Statistics(reader)

    print("PHI, vähintään 5 maalia ja 20 syöttöä:")
    matcher = And(
        HasAtLeast(5, "goals"),
        HasAtLeast(20, "assists"),
        PlaysIn("PHI")
    )

    for player in stats.matches(matcher):
        print(player)

    print("\nNYR, ei vähintään 2 maalia (Not):")
    matcher = And(
        Not(HasAtLeast(2, "goals")),
        PlaysIn("NYR")
    )

    for player in stats.matches(matcher):
        print(player)

    print("\nNYR, alle 2 maalia (HasFewerThan):")
    matcher = And(
        HasFewerThan(2, "goals"),
        PlaysIn("NYR")
    )

    for player in stats.matches(matcher):
        print(player)

    print("\nKaikki pelaajat (All):")
    print(len(stats.matches(All())))

    print("\nVähintään 45 maalia tai 70 syöttöä (Or):")
    matcher = Or(
        HasAtLeast(45, "goals"),
        HasAtLeast(70, "assists")
    )

    for player in stats.matches(matcher):
        print(player)

    print("\nVähintään 70 pistettä, joukkue COL, FLA tai BOS:")
    matcher = And(
        HasAtLeast(70, "points"),
        Or(
            PlaysIn("COL"),
            PlaysIn("FLA"),
            PlaysIn("BOS")
        )
    )

    for player in stats.matches(matcher):
        print(player)


if __name__ == "__main__":
    main()