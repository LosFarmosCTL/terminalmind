from itertools import product
from typing import final, override

from terminalmind.board.board import Board, BoardRow
from terminalmind.board.pin import Pin
from terminalmind.codebreaker.breaker import CodeBreaker


@final
class CPUCodeBreaker(CodeBreaker):
    def __init__(self, positions: int, colors: int, board: Board | None = None) -> None:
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

        if board is not None:
            for i in range(len(board.rows)):
                self.possible_codes = [
                    code
                    for code in self.possible_codes
                    if self._evaluate(board.rows[i].pins, code) == board.feedbacks[i].pins
                ]

    @override
    def get_guess(self, board: Board) -> BoardRow:
        if len(board.rows) == 0:
            return BoardRow(pins=self.initial_guess)
        else:
            last_feedback = board.feedbacks[-1].pins

            self.possible_codes = [
                code for code in self.possible_codes if self._evaluate(board.rows[-1].pins, code) == last_feedback
            ]

            return BoardRow(pins=self.possible_codes[0])

    def _evaluate(self, guess: list[Pin], code: list[Pin]) -> list[Pin]:
        _guess: list[Pin | None] = [pin for pin in guess]
        _code: list[Pin | None] = [pin for pin in code]

        feedback: list[Pin] = []
        for i in range(len(_guess)):
            if _guess[i] == _code[i]:
                feedback.append(Pin(8))
                _code[i] = None

        for i in range(len(_guess)):
            if _guess[i] in _code:
                feedback.append(Pin(7))
                _code[_code.index(_guess[i])] = None

        return feedback
