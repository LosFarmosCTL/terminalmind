from typing import final, overload

from terminalmind.board.pin import Pin


@final
class Board:
    def __init__(self, rows: int, columns: int) -> None:
        self.noOfRows = rows
        self.noOfColumns = columns

        self.rows: list[BoardRow | None] = []

    def addRow(self, pins: list[Pin]):
        if len(self.rows) >= self.noOfRows:
            raise Exception("maximum number of rows reached")
        elif len(pins) != self.noOfColumns:
            raise Exception("incorrect number of pins in row")

        self.rows.append(BoardRow(pins))


@final
class BoardRow:
    def __init__(self, pins: list[Pin]) -> None:
        self.pins = pins

    def pinString(self):
        return "".join([str(pin.value) for pin in self.pins])


@final
class Feedback:
    @overload
    def __init__(self, pins: list[Pin]) -> None: ...

    @overload
    def __init__(self, *, pinString: str) -> None: ...

    def __init__(self, pins: list[Pin] | None = None, *, pinString: str | None = None) -> None:
        if pins is not None:
            self.pins = pins
        elif pinString is not None:
            self.pins = [Pin(int(pin)) for pin in pinString]
