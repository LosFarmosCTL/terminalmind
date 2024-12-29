from typing import Protocol

from terminalmind.board.board import Board, BoardRow


class CodeBreaker(Protocol):
    def getGuess(self, board: Board) -> BoardRow: ...
