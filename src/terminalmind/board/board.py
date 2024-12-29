from typing import final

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


@final
class Feedback:
    def __init__(self, pins: list[Pin]) -> None:
        self.pins = pins
