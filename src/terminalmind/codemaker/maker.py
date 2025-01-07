from typing import Protocol

from terminalmind.board.board import BoardRow, Feedback


class CodeMaker(Protocol):
    def get_feedback(self, row: BoardRow) -> Feedback: ...
