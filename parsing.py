from attrs import frozen

from board import Board


@frozen
class Parser:
    def parse(self, *, text: str) -> tuple[tuple[int, ...], tuple[Board, ...]]:
        draws_block, *board_blocks = text.strip().split("\n\n")

        draws = tuple(int(number) for number in draws_block.split(","))
        boards = tuple(self._parse_board(block) for block in board_blocks)

        return draws, boards

    def _parse_board(self, block: str) -> Board:
        rows = tuple(
            tuple(int(number) for number in row.split()) for row in block.splitlines()
        )

        return Board(rows=rows)
