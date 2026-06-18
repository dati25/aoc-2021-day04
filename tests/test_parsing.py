from board import Board
from parsing import Parser


class ParserTest:
    def test_parses_draws_and_boards(self) -> None:
        text = "1,2,3\n\n4 5\n6 7\n\n8 9\n10 11"

        draws, boards = Parser().parse(text=text)

        assert draws == (1, 2, 3)
        assert boards == (
            Board(rows=((4, 5), (6, 7))),
            Board(rows=((8, 9), (10, 11))),
        )
