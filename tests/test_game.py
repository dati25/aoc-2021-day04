from test_board import make_board

from board import Board
from game import Game


def make_game(draws: tuple[int, ...] = (), boards: tuple[Board, ...] = ()) -> Game:
    return Game(draws=draws, boards=boards)


class GameTest:
    def test_score_is_sum_of_unmarked_numbers_times_last_drawn(self) -> None:
        board = make_board(rows=((1, 2), (3, 4)))
        drawn = {1, 4}

        score = make_game().score(board=board, drawn_numbers=drawn, last_drawn=4)

        assert score == 20

    def test_winning_turn_when_a_row_completes_first(self) -> None:
        board = make_board(rows=((1, 2, 3), (4, 5, 6), (7, 8, 9)))

        turn = make_game(draws=(1, 2, 3, 4, 5, 6, 7, 8, 9)).winning_turn(board=board)

        assert turn == 2

    def test_winning_turn_when_a_column_completes_first(self) -> None:
        board = make_board(rows=((1, 2, 3), (4, 5, 6), (7, 8, 9)))

        turn = make_game(draws=(1, 4, 7, 2, 3, 5, 6, 8, 9)).winning_turn(board=board)

        assert turn == 2
