from helpers import make_board


class BoardTest:
    def test_lines_are_the_rows_and_columns(self) -> None:
        board = make_board(rows=((1, 2, 3), (4, 5, 6)))

        assert board.lines == (
            (1, 2, 3),
            (4, 5, 6),
            (1, 4),
            (2, 5),
            (3, 6),
        )

    def test_numbers_are_all_cells_flattened(self) -> None:
        board = make_board(rows=((1, 2, 3), (4, 5, 6)))

        assert board.numbers == (1, 2, 3, 4, 5, 6)
