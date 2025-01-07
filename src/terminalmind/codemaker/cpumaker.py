import random
from typing import final, override

from terminalmind.board.board import BoardRow, Feedback
from terminalmind.board.pin import Pin
from terminalmind.codemaker.maker import CodeMaker


@final
class CPUCodeMaker(CodeMaker):
    def __init__(self, positions: int, colors: int, code: BoardRow | None = None) -> None:
        super().__init__()
        self.positions = positions
        self.colors = colors

        if code is not None:
            self.code = code
        else:
            pins: list[Pin] = []
            for _ in range(positions):
                pins.append(Pin(random.randint(1, colors)))
            self.code = BoardRow(pins)

    @override
    def get_feedback(self, row: BoardRow) -> Feedback:
        pins: list[Pin] = []

        for i in range(self.positions):
            if self.code.pins[i] == row.pins[i]:
                pins.append(Pin.BLACK)
            elif row.pins[i] in self.code.pins:
                pins.append(Pin.WHITE)

        return Feedback(pins)
