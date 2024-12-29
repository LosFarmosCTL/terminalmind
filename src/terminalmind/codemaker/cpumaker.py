from typing import final, override
from terminalmind.board.board import BoardRow, Feedback
from terminalmind.codemaker.maker import CodeMaker


@final
class CPUCodeMaker(CodeMaker):
    # TODO: add initializer to load stored game
    def __init__(self):
        super().__init__()
        # TODO: initialize with random code
        # self.code =

    @override
    def getFeedback(self, row: BoardRow) -> Feedback:
        raise NotImplementedError
