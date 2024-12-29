from typing import Callable, final, override
from terminalmind.board.board import BoardRow, Feedback
from terminalmind.codemaker.maker import CodeMaker


@final
class HumanCodeMaker(CodeMaker):
    # TODO: add initializer to load stored game
    def __init__(self, code: BoardRow, onFeedbackRequested: Callable[[], Feedback]) -> None:
        super().__init__()
        self.code = code
        self.onFeedbackRequested = onFeedbackRequested

    # TODO: if the player gives unplausible/incorrect feedback, an exception could be used to abort the game
    @override
    def getFeedback(self, row: BoardRow) -> Feedback:
        # TODO: onFeedbackRequested has to be connected to the UI
        return self.onFeedbackRequested()
