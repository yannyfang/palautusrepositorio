class TennisGame:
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
        points = 0

        if self.player1_points == self.player2_points:
            if self.player1_points == 0:
                score = "Love-All"
            elif self.player1_points == 1:
                score = "Fifteen-All"
            elif self.player1_points == 2:
                score = "Thirty-All"
            else:
                score = "Deuce"
        elif self.player1_points >= 4 or self.player2_points >= 4:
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
            for i in range(1, 3):
                if i == 1:
                    points = self.player1_points
                else:
                    score = score + "-"
                    points = self.player2_points

                if points == 0:
                    score = score + "Love"
                elif points == 1:
                    score = score + "Fifteen"
                elif points == 2:
                    score = score + "Thirty"
                elif points == 3:
                    score = score + "Forty"

        return score