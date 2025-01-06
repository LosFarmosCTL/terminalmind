# pyright:basic
from typing import Callable, Any
from TermTk.TTkCore.ttk import TTkKeyEvent
from TermTk.TTkWidgets import TTkWidget
import TermTk as ttk
from TermTk import TTkInput, TTkTerm


# import terminalmind.UI.titlescreen as titlescreen
from TermTk import TTkLayout
from terminalmind.UI.abstractscreen import AbstractScreen
from terminalmind.UI.gamescreen import GamesScreen
from terminalmind.UI.titlescreen import TitleScreen
from terminalmind.UI.abstractmanager import AbstractManager


class UIManager(AbstractManager):
    # TODO: instantiate all classes because it doesnt make a difference anyway but looks nicer

    root: ttk.TTk
    keycallbackFunc: Callable
    currentGame: AbstractScreen = None  # pyright:ignore
    titleScreen: AbstractScreen

    def __init__(self):
        self.root = ttk.TTk()
        self.keycallbackFunc = Callable
        # init all screens here
        self.firstStart()

    def quit(self):
        self.root.quit()
        return

    @staticmethod
    def logging(text: Any):
        with open("logMain.log", "a") as file:
            file.write(text.__str__())
            file.write("\n")

    def loadSavedGame(self, savegame):
        pass

    def createNewGame(self, targetScreen: str):
        if targetScreen == "breaker":
            UIManager.currentGame = GamesScreen(role="breaker", manager=self)
        elif targetScreen == "maker":
            UIManager.currentGame = GamesScreen(role="maker", manager=self)

        if UIManager.currentGame is not None:
            self.evalNextScreen(UIManager.currentGame.getScreen())
        else:
            return self.titleScreen.getScreen()

    def evalNextScreen(
        self,
        screen: tuple[TTkLayout, list[TTkWidget], Callable[[TTkKeyEvent], None]],
    ) -> None:
        """
        evaluates based on the return of the last call what should
        be shown now and defined the callbacks
        args:
        screen[0]: the Layout of the screen
        screen[1]: an array of TTkWidgets that the screen is supposed display
        screen[2]: the keycallback function of the specific screen
        """
        self.root.setLayout(screen[0])
        for widget in screen[1]:
            self.root.addWidget(widget)

        TTkInput.inputEvent.disconnect(self.keycallbackFunc)
        self.keycallbackFunc = screen[2]
        # wUIManager.logging(UIManager.keycallbackFunc)
        TTkInput.inputEvent.connect(self.keycallbackFunc)

    def firstStart(self) -> None:
        self.titleScreen = TitleScreen(self)
        TTkInput.init()

        TTkInput.close()
        TTkTerm.setEcho(True)

        screenReturn: tuple[TTkLayout, list[TTkWidget], Callable[[TTkKeyEvent], None]] = self.titleScreen.getScreen()
        self.root.setLayout(screenReturn[0])
        returnedWidgets: list[TTkWidget] = screenReturn[1]
        for widget in returnedWidgets:
            self.root.addWidget(widget)

        # UIManager.logging(screenReturn[2])
        self.keycallbackFunc = screenReturn[2]
        TTkInput.inputEvent.connect(self.keycallbackFunc)

        self.root.mainloop()

    def receiveEvaluation(self, eval: list[int]) -> None:
        pass
        # UIManager.currentGame.receiveEvaluation(eval)

    def receiveGuess(self, guess: list[int]) -> None:
        pass
        # UIManager.currentGame.receiveGuess(guess)

    def resumeGame(self):
        pass


def main() -> None:
    pass


if __name__ == "__main__":
    UI = UIManager()
