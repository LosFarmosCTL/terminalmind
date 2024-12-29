from typing import final
from terminalmind.game import Game


@final
class TerminalMind:
    currentGame: Game | None = None

    def run(self) -> None:
        # TODO: initialize UI, bind controls to actions
        # e.g. create new game on button presses, save state on cancel etc.
        raise NotImplementedError
