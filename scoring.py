from attrs import frozen

from board import Board
from game import Game


@frozen
class Scorer:
    def first_winner_score(self, *, game: Game) -> int:
        first_winner = min(
            game.boards, key=lambda board: self.winning_turn(game=game, board=board)
        )

        return self._score_at_win(game=game, board=first_winner)

    def last_winner_score(self, *, game: Game) -> int:
        last_winner = max(
            game.boards, key=lambda board: self.winning_turn(game=game, board=board)
        )

        return self._score_at_win(game=game, board=last_winner)

    def winning_turn(self, *, game: Game, board: Board) -> int:
        drawn_at = {number: index for index, number in enumerate(game.draws)}
        completion_turns = (
            max(drawn_at[number] for number in line) for line in board.lines
        )

        return min(completion_turns)

    def score_at_turn(self, *, game: Game, board: Board, turn: int) -> int:
        drawn_numbers = set(game.draws[: turn + 1])
        last_drawn = game.draws[turn]
        unmarked_total = sum(
            number for number in board.numbers if number not in drawn_numbers
        )

        return unmarked_total * last_drawn

    def _score_at_win(self, *, game: Game, board: Board) -> int:
        turn = self.winning_turn(game=game, board=board)

        return self.score_at_turn(game=game, board=board, turn=turn)
