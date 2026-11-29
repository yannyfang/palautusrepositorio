class TennisGame:
    POINTS_TO_WIN = 4
    DEUCE_POINTS = 3
    SCORE_NAMES = {0: "Love", 1: "Fifteen", 2: "Thirty", 3: "Forty"}

    def __init__(self, player1_name, player2_name):
        self.player1_name = player1_name
        self.player2_name = player2_name
        self.player1_points = 0
        self.player2_points = 0

    def won_point(self, player_name):
        if player_name == "player1":
            self.player1_points += 1
        else:
            self.player2_points += 1

    def get_score(self):
        score = ""

        if self.player1_points == self.player2_points:
            if self.player1_points >= self.DEUCE_POINTS:
                score = "Deuce"
            else:
                score = self.SCORE_NAMES[self.player1_points] + "-All"
        elif (self.player1_points >= self.POINTS_TO_WIN
                or self.player2_points >= self.POINTS_TO_WIN):
            difference = self.player1_points - self.player2_points

            if difference == 1:
                score = "Advantage player1"
            elif difference == -1:
                score = "Advantage player2"
            elif difference >= 2:
                score = "Win for player1"
            else:
                score = "Win for player2"
        else:
            score = (self.SCORE_NAMES[self.player1_points] + "-"
                     + self.SCORE_NAMES[self.player2_points])

        return score