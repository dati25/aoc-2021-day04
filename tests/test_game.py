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
