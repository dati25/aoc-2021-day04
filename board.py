from itertools import chain

from attrs import frozen


@frozen
class Board:
    rows: tuple[tuple[int, ...], ...]

    @property
    def columns(self) -> tuple[tuple[int, ...], ...]:
        return tuple(zip(*self.rows))

    @property
    def lines(self) -> tuple[tuple[int, ...], ...]:
        return self.rows + self.columns

    @property
    def numbers(self) -> tuple[int, ...]:
        return tuple(chain.from_iterable(self.rows))
