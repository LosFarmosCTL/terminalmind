from collections.abc import Callable
from typing import final, override
from terminalmind.board.board import Board, BoardRow
from terminalmind.codebreaker.breaker import CodeBreaker


@final
class HumanCodeBreaker(CodeBreaker):
    def __init__(self, onGuessRequested: Callable[[], BoardRow]):
        self.onGuessRequested = onGuessRequested

    @override
    def getGuess(self, board: Board) -> BoardRow:
        return self.onGuessRequested()
