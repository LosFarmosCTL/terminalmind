from typing import Protocol

from terminalmind.board.board import BoardRow, Feedback


class CodeMaker(Protocol):
    def getFeedback(self, row: BoardRow) -> Feedback: ...
