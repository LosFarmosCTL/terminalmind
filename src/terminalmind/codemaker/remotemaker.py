from dataclasses import asdict, dataclass
from typing import Any, final, override

import requests

from terminalmind.board.board import BoardRow, Feedback
from terminalmind.codemaker.maker import CodeMaker


@final
class RemoteCodeMaker(CodeMaker):
    def __init__(
        self, ip: str, port: int, positions: int, colors: int, gamerid: str, gameid: int | None = None
    ) -> None:
        self.url = "http://" + ip + ":" + str(port)

        if gameid is not None:
            self.gameid = gameid
            self.gamerid = gamerid
            self.positions = positions
            self.colors = colors
        else:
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
    def get_feedback(self, row: BoardRow) -> Feedback:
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
