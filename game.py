from attrs import frozen

from board import Board


@frozen(kw_only=True)
class Game:
    draws: tuple[int, ...]
    boards: tuple[Board, ...]

    @property
    def _drawn_at(self) -> dict[int, int]:
        return {n: i for i, n in enumerate(self.draws)}

    def winning_turn(self, board: Board) -> int:
        completion_turns = (
            max(self._drawn_at[n] for n in line) for line in board.lines
        )

        return min(completion_turns)

    def score(self, board: Board, drawn_numbers: set[int], last_drawn: int) -> int:
        unmarked_total = sum(n for n in board.numbers if n not in drawn_numbers)

        return unmarked_total * last_drawn
