from typing import final, overload

from terminalmind.board.board import Board
from terminalmind.codebreaker.breaker import CodeBreaker
from terminalmind.codebreaker.cpubreaker import CPUCodeBreaker
from terminalmind.codebreaker.humanbreaker import HumanCodeBreaker
from terminalmind.codemaker.cpumaker import CPUCodeMaker
from terminalmind.codemaker.humanmaker import HumanCodeMaker
from terminalmind.codemaker.maker import CodeMaker
from terminalmind.codemaker.remotemaker import RemoteCodeMaker
from terminalmind.save import GameData, Player


@final
class Game:
    @overload
    def __init__(self, rows: int, cols: int, maker: CodeMaker, breaker: CodeBreaker, colors: int) -> None: ...

    @overload
    def __init__(self, *, data: GameData) -> None: ...

    def __init__(
        self,
        rows: int | None = None,
        cols: int | None = None,
        maker: CodeMaker | None = None,
        breaker: CodeBreaker | None = None,
        colors: int | None = None,
        *,
        data: GameData | None = None,
    ) -> None:
        if data is not None:
            self.board = data.board
            self.colors = data.colors

            match data.maker:
                case Player.HUMAN:
                    # TODO: connect UI
                    if data.code is None:
                        raise Exception("human maker requires code")
                    self.maker = HumanCodeMaker(code=data.code)
                case Player.CPU:
                    if data.code is None:
                        raise Exception("CPU maker requires code")
                    self.maker = CPUCodeMaker(data.board.noOfColumns, data.colors, data.code)
                case Player.REMOTE:
                    if data.ip is None or data.port is None or data.gamerid is None or data.gameid is None:
                        raise Exception("remote game requires IP, port, gamerid, and gameid")

                    self.maker = RemoteCodeMaker(
                        data.ip, data.port, self.board.noOfColumns, data.colors, data.gamerid, data.gameid
                    )

            match data.breaker:
                case Player.HUMAN:
                    # TODO: connect UI
                    self.breaker = HumanCodeBreaker()
                case Player.CPU:
                    # TODO: serialize state of CPUCodeBreaker algorithm
                    self.breaker = CPUCodeBreaker(data.board.noOfColumns, data.colors)
                case _:
                    raise Exception("invalid breaker type")

            self.gameid = data.gameid
            self.gamerid = data.gamerid
            self.ip = data.ip
            self.port = data.port
        elif rows is not None and cols is not None and maker is not None and breaker is not None:
            self.board = Board(rows, cols)

            self.maker = maker
            self.breaker = breaker

    def get_game_state(self) -> GameData:
        maker = (
            (Player.HUMAN, self.maker.code)
            if isinstance(self.maker, HumanCodeMaker)
            else (Player.CPU, self.maker.code)
            if isinstance(self.maker, CPUCodeMaker)
            else (Player.REMOTE, None)
        )

        breaker = Player.HUMAN if isinstance(self.breaker, HumanCodeBreaker) else Player.CPU

        return GameData(
            code=maker[1],
            board=self.board,
            colors=self.colors,
            maker=maker[0],
            breaker=breaker,
            gameid=self.gameid,
            gamerid=self.gamerid,
            ip=self.ip,
            port=self.port,
        )

    # TODO: initializer that creates a new game from saved state and a way to return a serializable game state for saving
