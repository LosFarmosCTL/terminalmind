from typing import final
from terminalmind.UI.uimanager import UIManager
from terminalmind.board.board import BoardRow
from terminalmind.codebreaker.breaker import CodeBreaker
from terminalmind.codebreaker.cpubreaker import CPUCodeBreaker
from terminalmind.codebreaker.humanbreaker import HumanCodeBreaker
from terminalmind.codemaker.cpumaker import CPUCodeMaker
from terminalmind.codemaker.humanmaker import HumanCodeMaker
from terminalmind.codemaker.maker import CodeMaker
from terminalmind.codemaker.remotemaker import RemoteCodeMaker
from terminalmind.game import Game


@final
class TerminalMind:
    currentGame: Game | None = None
    ui: UIManager

    def __init__(self) -> None:
        # TODO: initialize UI, bind controls to actions
        # e.g. create new game on button presses, save state on cancel etc.

        TerminalMind.ui = UIManager(self.startGame, self.inputFeedback, self.inputGuess)

    def startGame(
        self,
        positions: int,
        colors: int,
        ip: str | None = None,
        port: int | None = None,
        gamerid: str | None = None,
        player: str | None = None,
        role: str | None = None,
    ) -> None:
        if ip is not None and port is not None and gamerid is not None and player is not None:
            maker = RemoteCodeMaker(ip, port, positions, colors, gamerid)

            breaker: CodeBreaker | None = None  # pyright:ignore[reportRedeclaration]
            if player == "human":
                breaker = HumanCodeBreaker()
            else:
                breaker = CPUCodeBreaker(positions, colors)

            self.currentGame = Game(
                self.guess, self.evaluate, positions=positions, maker=maker, breaker=breaker, colors=colors
            )
        else:
            maker: CodeMaker | None = None
            breaker: CodeBreaker | None = None
            if role == "maker":
                maker = HumanCodeMaker(code=BoardRow([]))
                breaker = CPUCodeBreaker(positions, colors)
            else:
                maker = CPUCodeMaker(positions, colors)
                breaker = HumanCodeBreaker()

            self.currentGame = Game(
                self.guess,
                self.evaluate,
                positions=positions,
                maker=maker,
                breaker=breaker,
                colors=colors,
            )

        UIManager.logging(
            f"Game started with {self.currentGame.board.positions} positions and {self.currentGame.colors} colors"
        )

    def inputFeedback(self, feedback: list[int]) -> None:
        if self.currentGame is not None:
            self.currentGame.receive_evaluation(feedback)

    def inputGuess(self, guess: list[int]):
        if self.currentGame is not None:
            self.currentGame.receive_guess(guess)
            UIManager.logging("received guess")

    def evaluate(self, feedback: list[int]) -> None:
        UIManager.uiman.receiveEvaluation(feedback)

    def guess(self, guess: list[int]) -> None:
        UIManager.uiman.receiveGuess(guess)
