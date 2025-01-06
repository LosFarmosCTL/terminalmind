from dataclasses import asdict, dataclass
from typing import Any, final, override

import requests

from terminalmind.board.board import BoardRow, Feedback
from terminalmind.codemaker.maker import CodeMaker


@final
class RemoteCodeMaker(CodeMaker):
    # TODO: add initializer to load stored game
    def __init__(self, ip: str, port: int, positions: int, colors: int, gamerid: str):
        self.url = "http://" + ip + ":" + str(port)

        data = asdict(GameData(gameid=0, gamerid=gamerid, positions=positions, colors=colors, value=""))

        try:
            resJson: dict[str, Any] = requests.post(url=self.url, json=data).json()  # pyright:ignore[reportExplicitAny]
        except requests.exceptions.RequestException:
            raise Exception("Could not connect to server")

        result = GameData(**resJson)  # pyright:ignore[reportAny]

        self.gameid = result.gameid
        self.gamerid = result.gamerid
        self.positions = result.positions
        self.colors = result.colors

    @override
    def getFeedback(self, row: BoardRow) -> Feedback:
        data = asdict(
            GameData(
                gameid=self.gameid,
                gamerid=self.gamerid,
                positions=self.positions,
                colors=self.colors,
                value=row.pinString(),
            )
        )

        try:
            resJson: dict[str, Any] = requests.post(url=self.url, json=data).json()  # pyright:ignore[reportExplicitAny]
        except requests.exceptions.RequestException:
            raise Exception("Could not connect to server")

        result = GameData(**resJson)  # pyright:ignore[reportAny]

        return Feedback(pinString=result.value)


@dataclass
class GameData:
    gameid: int
    gamerid: str
    positions: int
    colors: int
    value: str
