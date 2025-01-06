from itertools import product
from typing import final, override

from terminalmind.board.board import Board, BoardRow
from terminalmind.board.pin import Pin
from terminalmind.codebreaker.breaker import CodeBreaker


@final
class CPUCodeBreaker(CodeBreaker):
    def __init__(self, positions: int, colors: int) -> None:
        super().__init__()

        self.positions = positions
        self.colors = colors

        self.possible_codes: list[list[Pin]] = [
            list(map(Pin, comb)) for comb in product(range(1, colors + 1), repeat=self.positions)
        ]

        self.initial_guess: list[Pin] = []
        i = 1
        while len(self.initial_guess) < self.positions:
            if len(self.initial_guess) + 2 <= self.positions:
                self.initial_guess.extend([Pin(i), Pin(i)])
            else:
                self.initial_guess.append(Pin(i))
            i += 1

    @override
    def getGuess(self, board: Board) -> BoardRow:
        if len(board.rows) == 0:
            return BoardRow(pins=self.initial_guess)
        else:
            return BoardRow(pins=self.possible_codes.pop(0))
