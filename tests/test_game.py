from test_board import make_board

from board import Board
from game import Game


def make_game(draws: tuple[int, ...] = (), boards: tuple[Board, ...] = ()) -> Game:
    return Game(draws=draws, boards=boards)


class GameTest:
    def test_score_is_sum_of_unmarked_numbers_times_last_drawn(self) -> None:
        board = make_board(
            rows=(
                (14, 21, 17, 24, 4),
                (10, 16, 15, 9, 19),
                (18, 8, 23, 26, 20),
                (22, 11, 13, 6, 5),
                (2, 0, 12, 3, 7),
            )
        )
        drawn = {7, 4, 9, 5, 11, 17, 23, 2, 0, 14, 21, 24}

        score = make_game().score(board=board, drawn_numbers=drawn, last_drawn=24)

        assert score == 4512

    def test_winning_turn_when_a_row_completes_first(self) -> None:
        board = make_board(rows=((1, 2, 3), (4, 5, 6), (7, 8, 9)))

        turn = make_game(draws=(1, 2, 3, 4, 5, 6, 7, 8, 9)).winning_turn(board=board)

        assert turn == 2

    def test_winning_turn_when_a_column_completes_first(self) -> None:
        board = make_board(rows=((1, 2, 3), (4, 5, 6), (7, 8, 9)))

        turn = make_game(draws=(1, 4, 7, 2, 3, 5, 6, 8, 9)).winning_turn(board=board)

        assert turn == 2
