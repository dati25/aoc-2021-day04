from attrs import frozen

from board import Board


@frozen(kw_only=True)
class Game:
    draws: tuple[int, ...]
    boards: tuple[Board, ...]

    @property
    def _drawn_at(self) -> dict[int, int]:
        return {number: index for index, number in enumerate(self.draws)}

    def winning_turn(self, board: Board) -> int:
        completion_turns = (
            max(self._drawn_at[number] for number in line) for line in board.lines
        )

        return min(completion_turns)

    def score(self, *, board: Board, drawn_numbers: set[int], last_drawn: int) -> int:
        unmarked_total = sum(
            number for number in board.numbers if number not in drawn_numbers
        )

        return unmarked_total * last_drawn

    def _score_at_win(self, board: Board) -> int:
        turn = self.winning_turn(board)
        drawn_numbers = set(self.draws[: turn + 1])
        last_drawn = self.draws[turn]

        return self.score(
            board=board, drawn_numbers=drawn_numbers, last_drawn=last_drawn
        )

    @property
    def first_winner_score(self) -> int:
        first_winner = min(self.boards, key=self.winning_turn)

        return self._score_at_win(first_winner)

    @property
    def last_winner_score(self) -> int:
        last_winner = max(self.boards, key=self.winning_turn)

        return self._score_at_win(last_winner)
