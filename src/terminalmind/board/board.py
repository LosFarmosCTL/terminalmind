from dataclasses import dataclass
from typing import final, overload

from terminalmind.board.pin import Pin


@final
@dataclass
class Board:
    def __init__(self, rows: int, positions: int) -> None:
        self.no_of_rows = rows
        self.positions = positions

        self.rows: list[BoardRow] = []
        self.feedbacks: list[Feedback] = []

    def add_row(self, pins: list[Pin]):
        if len(self.feedbacks) != len(self.rows):
            raise Exception("row can only be added after feedback")
        if len(self.rows) >= self.no_of_rows:
            raise Exception("maximum number of rows reached")
        elif len(pins) != self.positions:
            raise Exception("incorrect number of pins in row")

        self.rows.append(BoardRow(pins))

    def add_feedback(self, pins: list[Pin]):
        if len(self.feedbacks) >= self.no_of_rows:
            raise Exception("maximum number of feedbacks reached")
        if len(self.rows) == len(self.feedbacks):
            raise Exception("feedback can only be added after a row")
        elif len(pins) > self.positions:
            raise Exception("incorrect number of pins in feedback")

        self.feedbacks.append(Feedback(pins))


@final
@dataclass
class BoardRow:
    def __init__(self, pins: list[Pin]) -> None:
        self.pins = pins

    def pinString(self):
        return "".join([str(pin.value) for pin in self.pins])


@final
@dataclass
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

    def pinString(self):
        return "".join([str(pin.value) for pin in self.pins])
