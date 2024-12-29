from typing import final, override
from terminalmind.board.board import Board, BoardRow
from terminalmind.codebreaker.breaker import CodeBreaker


@final
class CPUCodeBreaker(CodeBreaker):
    def __init__(self) -> None:
        super().__init__()

    @override
    def getGuess(self, board: Board) -> BoardRow:
        raise NotImplementedError
