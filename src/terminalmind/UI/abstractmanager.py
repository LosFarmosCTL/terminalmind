from abc import ABC, abstractmethod
from TermTk import TTkLayout, TTkWidget
from typing import Callable
from TermTk.TTkCore.ttk import TTkKeyEvent, TTkMouseEvent


class AbstractManager(ABC):
    @abstractmethod
    def quit(self):
        pass

    @abstractmethod
    def gotogame(self, role: str):
        pass

    @abstractmethod
    def evalNextScreen(
        self,
        screen: tuple[TTkLayout, list[TTkWidget], Callable[[TTkKeyEvent, TTkMouseEvent], None]],
    ):
        pass

    @abstractmethod
    def load(self):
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

    @abstractmethod
    def gototitle(self):
        pass

    @abstractmethod
    def gotoname(self):
        pass

    @abstractmethod
    def gotontinput(self, name: str):
        pass

    @abstractmethod
    def gotocpuorhuman(self, ip: str, port: int):
        pass

    @abstractmethod
    def gotochooseamountonline(self, player: str):
        pass

    @abstractmethod
    def gotochooseamountoffline(self, role: str):
        pass

    @abstractmethod
    def gotopause(self):
        pass

    @abstractmethod
    def gotosecret(self):
        pass

    @abstractmethod
    def gotowinorlose(self, win: bool):
        pass

    @abstractmethod
    def gotogamefromsecret(self, secret: list[int]):
        pass

    @abstractmethod
    def gotofromchooseamount(self, codelenght: int, maxcolors: int):
        pass

    @abstractmethod
    def feedback(self, feedback: list[int]):
        pass

    @abstractmethod
    def guess(self, guess: list[int]):
        pass
