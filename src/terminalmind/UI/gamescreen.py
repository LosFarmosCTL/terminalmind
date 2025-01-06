# pyright:basic
# pyright: reportArgumentType=false
# pyright: reportAssignmentType=false

from typing import Any, Callable
import TermTk as ttk
from TermTk import TTkK, TTkVBoxLayout
from TermTk.TTkCore.ttk import TTkKeyEvent
from TermTk.TTkWidgets import TTkFrame
from TermTk import TTkHBoxLayout, TTkString, TTkWidget
from TermTk import TTkLayout

from terminalmind.UI.abstractmanager import AbstractManager
from terminalmind.UI.abstractscreen import AbstractScreen
from terminalmind.board.pin import Pin


class GamesScreen(AbstractScreen):
    gametitle: str = "Game"
    evaluationtitle: str = "Evaluation"

    # maxheight should be like 650
    ruleframe: TTkFrame = TTkFrame(title="help", border=True, maxWidth=0x20)  # pyright:ignore
    gameframe: TTkFrame = TTkFrame(
        title=gametitle,  # pyright:ignore
        border=True,
        minWidth=0x20,
        maxWidth=0x30,
        paddingLeft=1000,
    )
    evalframe: TTkFrame = TTkFrame(
        title=evaluationtitle,  # pyright:ignore
        maxWidth=0x20,
        border=True,
        minWidth=0x15,
    )

    BORDROWS: int = 10
    BORDCOLUMNS: int = 5

    manager: AbstractManager

    backgroundColorGameboard: ttk.TTkColor = ttk.TTkColor.bg("#B7643E")
    backgroundColorEval: ttk.TTkColor = ttk.TTkColor.bg("#7F3300")

    holeColorGameboard: ttk.TTkColor = ttk.TTkColor.fg("#7F452B")
    holeColorEval: ttk.TTkColor = ttk.TTkColor.fg("#4C1D00")

    defaultGameBoardColor: ttk.TTkColor = (backgroundColorGameboard, holeColorGameboard)
    defaultEvalColor: ttk.TTkColor = (backgroundColorEval, holeColorEval)

    circle: TTkString = TTkString("⬤")

    # gridLayoutGame = TTkGridLayout(columnMinHeight=0x0, rowMinHeight=0x0,rowMaxHeight=0x0,layer=1)

    vboxLayoutGame: TTkVBoxLayout = TTkVBoxLayout()
    vboxLayoutEval: TTkVBoxLayout = TTkVBoxLayout()
    vboxlayoutRule: TTkVBoxLayout = TTkVBoxLayout()

    hboxlayoutGame: TTkHBoxLayout = TTkHBoxLayout()
    hboxlayoutgame2: TTkHBoxLayout = TTkHBoxLayout()

    hboxLayoutEval: TTkHBoxLayout = TTkHBoxLayout()
    hboxLayoutEval2: TTkHBoxLayout = TTkHBoxLayout()

    gameframe.setLayout(vboxLayoutGame)
    evalframe.setLayout(vboxLayoutEval)
    ruleframe.setLayout(vboxlayoutRule)

    vboxLayoutGame.addItem(hboxlayoutGame)
    vboxLayoutEval.addItem(hboxLayoutEval)

    # NOTE: for some reason adding an extra hboxlayout here makes it much better no idea why
    vboxLayoutGame.addItem(hboxlayoutgame2)
    vboxLayoutEval.addItem(hboxLayoutEval2)
    # NOTE: adding a THIRD one makes it even better?
    vboxLayoutGame.addItem(TTkHBoxLayout())
    vboxLayoutEval.addItem(TTkHBoxLayout())

    gameframe.style()["default"]["fillColor"] = backgroundColorGameboard  # GamesScreen.backgroundColorGameboard
    evalframe.style()["default"]["fillColor"] = backgroundColorEval

    @staticmethod
    def logging(text: Any):
        with open("logGamesScreen.log", "a") as file:
            file.write(text.__str__())
            file.write("\n")

    def loadSavedGame(self, savedGame: tuple[list[list[int]], list[list[int]]]):
        self.loadGameBoard(savedGame[0])
        self.loadEvalBoard(savedGame[1])

    def loadGameBoard(self, gameBoard: list[list[int]]):
        pass

    def loadEvalBoard(self, evalBoard: list[list[int]]):
        pass

    def initHelpMaker(self):
        pass

    def initHelpBreaker(self):
        pass

    def initBreaker(self, savedGame: tuple[tuple[int, int], list[list[int]], list[list[int]]]):
        pass

    def initMaker(self, savedGame: tuple[tuple[(int, int)], list[list[int]], list[list[int]]]):
        pass

    def __init__(
        self,
        manager: AbstractManager,
        role: str,
        savedGame: tuple[tuple[int, int], list[list[int]], list[list[int]]] = None,
    ):
        pass

    def keyCallBack(self, kevt: TTkKeyEvent):
        if kevt is not None:
            if kevt.key == "k":
                # logging("passed key check")
                self.manager.quit()
            else:
                self.evalInput(kevt)

    def evalInput(self, kevt: TTkKeyEvent):
        if kevt.key == TTkK.Key_Enter:
            self.send()
        if kevt.key == TTkK.Key_Space:
            pass
        if kevt.key == TTkK.Key_Backspace:
            self.removePin()
        if kevt.key == TTkK.Key_Escape:
            pass
        if kevt.key in ["1", "2", "3", "4", "5", "6", "7", "8"]:
            self.placePin(int(kevt.key))
            # GamesScreen.logging(f"current column: {self.currentColumn}")

    def placePin(self, color: int):
        raise NotImplementedError("this should never be called, if it does initialization went wrong")

    def placeGamepin(self, color: int):
        pass

    def placeEvalpin(self, color: int):
        pass

    def send(self):
        raise NotImplementedError(
            "this should never be called, it should be overwritten, if it does initialization went wrong"
        )

    def sendEval(self):
        # TODO: implement connection to backend here
        pass

    def sendGuess(self):
        # TODO: implement connection to backend here
        pass

    def removePin(self):
        raise NotImplementedError("this should never be called, if it does initialization went wrong")

    def removePinBreaker(self):
        pass

    def removePinMaker(self):
        pass

    def quitGame(self):
        pass

    def evalColor(self, color: int) -> ttk.TTkColor:
        # GamesScreen.logging(f"evalColor called with {Pin(color).name!r}")
        match Pin(color).name:
            case "RED":
                return ttk.TTkColor.fg("#FF0000")  # pyright:ignore
            case "GREEN":
                return ttk.TTkColor.fg("#00FF00")  # pyright:ignore
            case "YELLOW":
                return ttk.TTkColor.fg("#FFD800")  # pyright:ignore
            case "BLUE":
                return ttk.TTkColor.fg("#0000FF")  # pyright:ignore
            case "ORANGE":
                return ttk.TTkColor.fg("#FF6A00")  # pyright:ignore
            case "BROWN":
                return ttk.TTkColor.fg("#7F3300")  # pyright:ignore
            case "WHITE":
                return ttk.TTkColor.fg("#FFFFFF")  # pyright:ignore
            case "BLACK":
                return ttk.TTkColor.fg("#000000")  # pyright:ignore

    def nextRow(self):
        raise NotImplementedError("this should never be called, if it does initialization went wrong")

    def nextRowBreaker(self):
        pass

    def nextRowMaker(self):
        pass

    def getScreen(
        self,
    ) -> tuple[TTkLayout, list[TTkWidget], Callable[[TTkKeyEvent], None]]:
        raise NotImplementedError("this should never be called, if it does initialization went wrong")

    def getScreenBreaker(
        self,
    ) -> tuple[TTkLayout, list[TTkWidget], Callable[[TTkKeyEvent], None]]:
        widgetArray: list[TTkWidget] = [self.ruleframe, self.gameframe, self.evalframe]
        return TTkHBoxLayout(), widgetArray, self.keyCallBack

    def getScreenMaker(
        self,
    ) -> tuple[TTkLayout, list[TTkWidget], Callable[[TTkKeyEvent], None]]:
        widgetArray: list[TTkWidget] = [self.ruleframe, self.evalframe, self.gameframe]
        return TTkHBoxLayout(), widgetArray, self.keyCallBack
