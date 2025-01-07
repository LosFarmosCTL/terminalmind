from typing import Protocol

from terminalmind.board.board import Board, BoardRow


class CodeBreaker(Protocol):
    def get_guess(self, board: Board) -> BoardRow: ...
