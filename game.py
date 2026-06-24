from attrs import frozen

from board import Board


@frozen(kw_only=True)
class Game:
    draws: tuple[int, ...]
    boards: tuple[Board, ...]
