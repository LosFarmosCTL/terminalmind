import random
from typing import final, override

from terminalmind.board.board import BoardRow, Feedback
from terminalmind.board.pin import Pin
from terminalmind.codemaker.maker import CodeMaker


@final
class CPUCodeMaker(CodeMaker):
    # TODO: add initializer to load stored game
    def __init__(self, positions: int, colors: int):
        super().__init__()
        self.positions = positions
        self.colors = colors

        self.code: list[Pin] = []
        for _ in range(positions):
            self.code.append(Pin(random.randint(1, colors)))

    @override
    def getFeedback(self, row: BoardRow) -> Feedback:
        pins: list[Pin] = []

        for i in range(self.positions):
            if self.code[i] == row.pins[i]:
                pins.append(Pin.BLACK)
            elif row.pins[i] in self.code:
                pins.append(Pin.WHITE)

        return Feedback(pins)
