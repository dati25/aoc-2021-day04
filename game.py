from attrs import frozen

from board import Board


@frozen(kw_only=True)
class Game:
    draws: tuple[int, ...]
    boards: tuple[Board, ...]

    def score(self, board: Board, drawn_numbers: set[int], last_drawn: int) -> int:
        unmarked_total = sum(n for n in board.numbers if n not in drawn_numbers)

        return unmarked_total * last_drawn
