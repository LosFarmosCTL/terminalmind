from math import e
from typing import Callable, final, overload

from terminalmind.board.board import Board, BoardRow, Feedback
from terminalmind.board.pin import Pin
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
    def __init__(
        self,
        receiveGuess: Callable[[list[int]], None],
        receiveFeedback: Callable[[list[int]], None],
        positions: int,
        maker: CodeMaker,
        breaker: CodeBreaker,
        colors: int,
        rows: int = 10,
    ) -> None: ...

    @overload
    def __init__(
        self, receiveGuess: Callable[[list[int]], None], receiveFeedback: Callable[[list[int]], None], *, data: GameData
    ) -> None: ...

    def __init__(
        self,
        receiveGuess: Callable[[list[int]], None],
        receiveFeedback: Callable[[list[int]], None],
        positions: int | None = None,
        maker: CodeMaker | None = None,
        breaker: CodeBreaker | None = None,
        colors: int | None = None,
        rows: int = 10,
        *,
        data: GameData | None = None,
    ) -> None:
        self.receiveGuess = receiveGuess
        self.receiveFeedback = receiveFeedback

        if data is not None:
            self.board = data.board
            self.colors = data.colors

            match data.maker:
                case Player.HUMAN:
                    if data.code is None:
                        raise Exception("human maker requires code")
                    self.maker = HumanCodeMaker(code=data.code)
                case Player.CPU:
                    if data.code is None:
                        raise Exception("CPU maker requires code")
                    self.maker = CPUCodeMaker(data.board.positions, data.colors, data.code)
                case Player.REMOTE:
                    if data.ip is None or data.port is None or data.gamerid is None or data.gameid is None:
                        raise Exception("remote game requires IP, port, gamerid, and gameid")

                    self.maker = RemoteCodeMaker(
                        data.ip, data.port, self.board.positions, data.colors, data.gamerid, data.gameid
                    )

            match data.breaker:
                case Player.HUMAN:
                    # TODO: connect UI
                    self.breaker = HumanCodeBreaker()
                case Player.CPU:
                    self.breaker = CPUCodeBreaker(data.board.positions, data.colors, board=data.board)
                case _:
                    raise Exception("invalid breaker type")

            self.gameid = data.gameid
            self.gamerid = data.gamerid
            self.ip = data.ip
            self.port = data.port
        elif positions is not None and maker is not None and breaker is not None and colors is not None:
            self.board = Board(rows, positions)
            self.colors = colors

            self.maker = maker
            self.breaker = breaker

        self.breakermakergetter()

        # breakerGuess: BoardRow = self.breaker.get_guess(self.board)
        # if row is None:
        #   return

        # self.board.add_row(row.pins)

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

    def breakermakergetter(self, breakerguess=None):
        breakerGuess: BoardRow = self.breaker.get_guess(self.board)
        if len(breakerGuess.pins) == 0:
                return
        else:
            self.board.add_row(breakerGuess.pins)
            self.receiveGuess([pin.value for pin in breakerGuess.pins])

        if breakerguess is not None:    
            breakerGuess = breakerGuess
        feedback: Feedback = self.maker.get_feedback(breakerGuess)
        if len(feedback.pins) == 0:
            return
        else:
            self.board.add_feedback(feedback.pins)
            self.receiveFeedback([pin.value for pin in feedback.pins])

    def receive_evaluation(self, evaluation: list[int]) -> None:
        evaluation = [x for x in evaluation if x!=0]
        self.board.add_feedback([Pin(pin) for pin in evaluation])
        self.breakermakergetter()

    def receive_guess(self, guess: list[int]) -> None:
        self.board.add_row([Pin(pin) for pin in guess])
        row:BoardRow = BoardRow([Pin(pin) for pin in guess])
        self.breakermakergetter(row)

    # TODO: initializer that creates a new game from saved state and a way to return a serializable game state for saving
