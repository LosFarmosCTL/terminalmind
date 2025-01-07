from typing import final, override
from terminalmind.board.board import Board, BoardRow
from terminalmind.codebreaker.breaker import CodeBreaker


@final
class HumanCodeBreaker(CodeBreaker):
    def __init__(self):
        pass
        # self.onGuessRequested = onGuessRequested

    @override
    def get_guess(self, board: Board) -> BoardRow:
        # return self.onGuessRequested()
        return BoardRow([])
