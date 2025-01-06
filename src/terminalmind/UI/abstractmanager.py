from abc import ABC, abstractmethod
from TermTk import TTkLayout, TTkWidget
from typing import Callable
from TermTk.TTkCore.ttk import TTkKeyEvent, TTkMouseEvent


class AbstractManager(ABC):
    @abstractmethod
    def quit(self):
        pass

    @abstractmethod
    def createNewGame(self, role: str):
        pass

    @abstractmethod
    def evalNextScreen(
        self,
        screen: tuple[
            TTkLayout, list[TTkWidget], Callable[[TTkKeyEvent, TTkMouseEvent], None]
        ],
    ):
        pass

    @abstractmethod
    def loadSavedGame(self, savegame):
        pass

    @abstractmethod
    def receiveEvaluation(self, eval: list[int]):
        pass

    @abstractmethod
    def receiveGuess(self, guess: list[int]):
        pass

    @abstractmethod
    def resumeGame(self):
        pass
