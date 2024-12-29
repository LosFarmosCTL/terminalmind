from typing import final, override
from terminalmind.board.board import BoardRow, Feedback
from terminalmind.codemaker.maker import CodeMaker


@final
class RemoteCodeMaker(CodeMaker):
    # TODO: add initializer to load stored game
    def __init__(self, ip: str, port: int):
        self.ip = ip
        self.port = port
        # TODO: initialize game using http request

    @override
    def getFeedback(self, row: BoardRow) -> Feedback:
        raise NotImplementedError
