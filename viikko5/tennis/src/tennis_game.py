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
        if player_name == self.player1_name:
            self.player1_points += 1
        else:
            self.player2_points += 1

    def get_score(self):
        if self._is_tied():
            return self._tied_score()
        if self._is_endgame():
            return self._endgame_score()
        return self._ongoing_score()

    def _is_tied(self):
        return self.player1_points == self.player2_points

    def _is_endgame(self):
        return max(self.player1_points, self.player2_points) >= self.POINTS_TO_WIN

    def _tied_score(self):
        if self.player1_points >= self.DEUCE_POINTS:
            return "Deuce"
        return f"{self.SCORE_NAMES[self.player1_points]}-All"

    def _endgame_score(self):
        difference = self.player1_points - self.player2_points
        leader = self.player1_name if difference > 0 else self.player2_name
        if abs(difference) == 1:
            return f"Advantage {leader}"
        return f"Win for {leader}"

    def _ongoing_score(self):
        return (f"{self.SCORE_NAMES[self.player1_points]}-"
                f"{self.SCORE_NAMES[self.player2_points]}")