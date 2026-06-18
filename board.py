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
