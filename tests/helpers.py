from board import Board
from game import Game


def make_board(rows: tuple[tuple[int, ...], ...] = ((1, 2), (3, 4))) -> Board:
    return Board(rows=rows)


def make_game(draws: tuple[int, ...] = (), boards: tuple[Board, ...] = ()) -> Game:
    return Game(draws=draws, boards=boards)
