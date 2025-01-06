from abc import ABC, abstractmethod
from typing import Callable

from TermTk import TTkLabel, TTkLayout, TTkWidget
from TermTk.TTkCore.ttk import TTkKeyEvent


class AbstractScreen(ABC):
    @abstractmethod
    def keyCallBack(self, kevt: TTkKeyEvent):
        pass

    @abstractmethod
    def getScreen(
        self,
    ) -> tuple[TTkLayout, list[TTkWidget], Callable[[TTkKeyEvent], None]]:
        pass
