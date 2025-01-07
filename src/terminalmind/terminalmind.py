from typing import final
from terminalmind.codebreaker.humanbreaker import HumanCodeBreaker
from terminalmind.codemaker.cpumaker import CPUCodeMaker
from terminalmind.game import Game


@final
class TerminalMind:
    currentGame: Game | None = None

    def run(self) -> None:
        # TODO: initialize UI, bind controls to actions
        # e.g. create new game on button presses, save state on cancel etc.

        self.currentGame = Game(rows=10, cols=4, maker=CPUCodeMaker(5, 8), breaker=HumanCodeBreaker(), colors=8)
