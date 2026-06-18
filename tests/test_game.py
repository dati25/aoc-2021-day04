from test_board import make_board

from board import Board
from game import Game


def make_game(draws: tuple[int, ...] = (), boards: tuple[Board, ...] = ()) -> Game:
    return Game(draws=draws, boards=boards)


class GameTest:
    def test_score_at_turn_is_sum_of_unmarked_numbers_times_last_drawn(self) -> None:
        board = make_board(rows=((1, 2), (3, 4)))
        game = make_game(draws=(1, 4, 2, 3))

        score = game.score_at_turn(board=board, turn=1)

        assert score == 20

    def test_winning_turn_when_a_row_completes_first(self) -> None:
        board = make_board(rows=((1, 2, 3), (4, 5, 6), (7, 8, 9)))

        turn = make_game(draws=(1, 2, 3, 4, 5, 6, 7, 8, 9)).winning_turn(board=board)

        assert turn == 2

    def test_winning_turn_when_a_column_completes_first(self) -> None:
        board = make_board(rows=((1, 2, 3), (4, 5, 6), (7, 8, 9)))

        turn = make_game(draws=(1, 4, 7, 2, 3, 5, 6, 8, 9)).winning_turn(board=board)

        assert turn == 2

    def test_first_winner_score_is_the_earliest_board_to_win(self) -> None:
        early = make_board(rows=((1, 2), (3, 4)))
        late = make_board(rows=((5, 6), (7, 8)))
        game = make_game(draws=(1, 2, 5, 6, 3, 4, 7, 8), boards=(early, late))

        assert game.first_winner_score == 14

    def test_last_winner_score_is_the_latest_board_to_win(self) -> None:
        early = make_board(rows=((1, 2), (3, 4)))
        late = make_board(rows=((5, 6), (7, 8)))
        game = make_game(draws=(1, 2, 5, 6, 3, 4, 7, 8), boards=(early, late))

        assert game.last_winner_score == 90
