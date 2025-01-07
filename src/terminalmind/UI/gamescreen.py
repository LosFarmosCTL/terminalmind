# pyright:basic
# pyright: reportArgumentType=false
# pyright: reportAssignmentType=false

from typing import Any, Callable
import TermTk as ttk
from TermTk import TTkK, TTkVBoxLayout
from TermTk.TTkCore.ttk import TTkKeyEvent
from TermTk.TTkWidgets import TTkFrame, TTkLabel
from TermTk import TTkHBoxLayout, TTkString, TTkWidget
from TermTk import TTkLayout

from terminalmind.UI.abstractmanager import AbstractManager
from terminalmind.UI.abstractscreen import AbstractScreen
from terminalmind.board.pin import Pin
import terminalmind.UI.l10n as l10n


class GameScreen(AbstractScreen):
    gameTitle = l10n._("Game")
    evalTitle = l10n._("Evaluation")
    helpTitle = l10n._("help")
    # maxheight should be like 650
    ruleframe: TTkFrame = TTkFrame(title=helpTitle, border=True, maxWidth=0x20)  # pyright:ignore
    gameframe: TTkFrame = TTkFrame(
        title=gameTitle,  # pyright:ignore
        border=True,
        minWidth=0x20,
        maxWidth=0x30,
        maxHeight=0x30,
    )
    evalframe: TTkFrame = TTkFrame(
        title=evalTitle,  # pyright:ignore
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

    inputlock: bool = False

    REMOVE_TEXT = "Remove: Backspace \n"
    SEND_EVALUATION_TEXT = "Send Evaluation: Enter\n"
    SEND_GUESS_TEXT = "Send Guess: Enter\n"
    ENTER_NUMBER_7_8_TEXT = "Enter a number from 7-8\n"
    ENTER_NUMBER_1_8_TEXT = "Enter a number from 1-8\n"
    NUMBER_7_WHITE_TEXT = "7 -> White\n"
    NUMBER_8_BLACK_TEXT = "8 -> Black\n"
    NUMBER_1_RED_TEXT = "1 -> Red\n"
    NUMBER_2_GREEN_TEXT = "2 -> Green\n"
    NUMBER_3_YELLOW_TEXT = "3 -> Yellow\n"
    NUMBER_4_BLUE_TEXT = "4 -> Blue\n"
    NUMBER_5_ORANGE_TEXT = "5 -> Orange\n"
    NUMBER_6_BROWN_TEXT = "6 -> Brown\n"
    END_GAME_TEXT = "End Game: Spacebar\n"

    gameframe.style()["default"]["fillColor"] = backgroundColorGameboard  # GameScreen.backgroundColorGameboard
    evalframe.style()["default"]["fillColor"] = backgroundColorEval

    @staticmethod
    def logging(text: Any):
        with open("logGameScreen.txt", "a") as file:
            file.write(text.__str__())
            file.write("\n")

    def loadSavedGame(self, savedGame: tuple[list[list[int]], list[list[int]]]):
        self.loadGameBoard(savedGame[0])
        self.loadEvalBoard(savedGame[1])

    def loadGameBoard(self, gameBoard: list[list[int]]):
        for row in range(GameScreen.BORDROWS):
            for column in range(GameScreen.BORDCOLUMNS):
                if gameBoard[row][column] == 0:
                    return row, column

                self.pinArrayGameLabels[row][column].setColor(
                    self.evalColor(gameBoard[row][column]) + GameScreen.backgroundColorGameboard
                )
                self.pinArrayGame[row][column] = gameBoard[row][column]

    def loadEvalBoard(self, evalBoard: list[list[int]]):
        for row in range(GameScreen.BORDROWS):
            for column in range(GameScreen.BORDCOLUMNS):
                if evalBoard[row][column] == 0:
                    self.pinArrayEvalLabels[row][column].setColor(
                        GameScreen.backgroundColorEval + GameScreen.holeColorEval
                    )
                else:
                    self.pinArrayEvalLabels[row][column].setColor(
                        self.evalColor(evalBoard[row][column]) + GameScreen.backgroundColorEval
                    )
                self.pinArrayEval[row][column] = evalBoard[row][column]

    def initHelpMaker(self):
        self.vboxlayoutRule.addWidget(widget=TTkLabel(text=self.REMOVE_TEXT))
        self.vboxlayoutRule.addWidget(TTkLabel(text=self.SEND_EVALUATION_TEXT))
        self.vboxlayoutRule.addWidget(TTkLabel(text=self.ENTER_NUMBER_7_8_TEXT))
        self.vboxlayoutRule.addWidget(TTkLabel(text=self.NUMBER_7_WHITE_TEXT))
        self.vboxlayoutRule.addWidget(TTkLabel(text=self.NUMBER_8_BLACK_TEXT))

    def initHelpBreaker(self):
        self.vboxlayoutRule.addWidget(widget=TTkLabel(text=self.REMOVE_TEXT))
        self.vboxlayoutRule.addWidget(TTkLabel(text=self.SEND_GUESS_TEXT))
        self.vboxlayoutRule.addWidget(TTkLabel(text=self.ENTER_NUMBER_1_8_TEXT))
        self.vboxlayoutRule.addWidget(TTkLabel(text=self.NUMBER_1_RED_TEXT))
        self.vboxlayoutRule.addWidget(TTkLabel(text=self.NUMBER_2_GREEN_TEXT))
        self.vboxlayoutRule.addWidget(TTkLabel(text=self.NUMBER_3_YELLOW_TEXT))
        self.vboxlayoutRule.addWidget(TTkLabel(text=self.NUMBER_4_BLUE_TEXT))
        self.vboxlayoutRule.addWidget(TTkLabel(text=self.NUMBER_5_ORANGE_TEXT))
        self.vboxlayoutRule.addWidget(TTkLabel(text=self.NUMBER_6_BROWN_TEXT))
        self.vboxlayoutRule.addWidget(TTkLabel(text=self.NUMBER_7_WHITE_TEXT))
        self.vboxlayoutRule.addWidget(TTkLabel(text=self.NUMBER_8_BLACK_TEXT))
        self.vboxlayoutRule.addWidget(TTkLabel(text=self.END_GAME_TEXT))

    def initBreaker(self, savedGame: tuple[tuple[int, int], list[list[int]], list[list[int]]]):
        if savedGame is not None:
            self.loadSavedGame((savedGame[1], savedGame[2]))
            self.currentRow = savedGame[0][0]
            self.currentColumn = savedGame[0][1]

            self.pinArrayGameLabels[self.currentRow][self.currentColumn].setColor(
                GameScreen.backgroundColorGameboard + GameScreen.holeColorGameboard + ttk.TTkColor.BLINKING
            )

        else:
            self.currentColumn: int = 0
            self.currentRow: int = GameScreen.BORDROWS - 1
            # GameScreen.logging(f"{self.pinArrayGameLabels[0][0]}")
            self.pinArrayGameLabels[self.currentRow][self.currentColumn].setColor(
                GameScreen.backgroundColorGameboard + GameScreen.holeColorGameboard + ttk.TTkColor.BLINKING
            )
        self.initHelpBreaker()
        self.placePin = self.placeGamepin
        self.send = self.sendGuess
        self.removePin = self.removePinBreaker
        self.nextRow = self.nextRowBreaker
        self.getScreen = self.getScreenBreaker
        # GameScreen.logging(f"{self.pinArrayEvalLabels}")

    def initMaker(self, savedGame: tuple[tuple[(int, int)], list[list[int]], list[list[int]]]):
        if savedGame is not None:
            self.loadSavedGame((savedGame[1], savedGame[2]))
            self.currentRow = savedGame[0][0]
            self.currentColumn = savedGame[0][1]

            self.pinArrayEvalLabels[self.currentRow][self.currentColumn].setColor(
                GameScreen.backgroundColorEval + GameScreen.holeColorEval + ttk.TTkColor.BLINKING
            )
        else:
            self.currentColumn: int = 0
            self.currentRow: int = 0
            self.pinArrayEvalLabels[0][0].setColor(
                GameScreen.backgroundColorEval + GameScreen.holeColorEval + ttk.TTkColor.BLINKING
            )
        self.initHelpMaker()
        self.placePin = self.placeEvalpin
        self.send = self.sendEval
        self.removePin = self.removePinMaker
        self.nextRow = self.nextRowMaker
        self.getScreen = self.getScreenMaker

    def __init__(
        self,
        manager: AbstractManager,
        role: str,
        savedGame: tuple[tuple[int, int], list[list[int]], list[list[int]]] = None,
        maxColors=8,
        maxPositions=5,
    ):
        self.manager = manager
        self.BORDCOLUMNS = maxPositions
        self.validcolors = [str(i) for i in range(1, maxColors + 1)]
        self.pinArrayGameLabels: list[list[TTkLabel]] = [  # pyright:ignore
            [0 for i in range(self.BORDCOLUMNS)] for j in range(GameScreen.BORDROWS)
        ]
        self.pinArrayEvalLabels: list[list[TTkLabel]] = [  # pyright:ignore
            [0 for i in range(self.BORDCOLUMNS)] for j in range(GameScreen.BORDROWS)
        ]

        self.pinArrayEval: list[list[int]] = [[0 for i in range(self.BORDCOLUMNS)] for j in range(GameScreen.BORDROWS)]

        self.pinArrayGame: list[list[int]] = [[0 for i in range(self.BORDCOLUMNS)] for j in range(GameScreen.BORDROWS)]

        for x in range(GameScreen.BORDROWS):
            spacerlabelgame = TTkLabel()
            spacerlabelgame.style()["default"]["color"] = GameScreen.backgroundColorGameboard

            spacerlabeleval = TTkLabel()
            spacerlabeleval.style()["default"]["color"] = GameScreen.backgroundColorEval
            # add spacer labels to the right side
            for y in range(self.BORDCOLUMNS):
                gamelabel = TTkLabel(text=GameScreen.circle)
                gamelabel.style()["default"]["color"] = (
                    GameScreen.backgroundColorGameboard + GameScreen.holeColorGameboard  # ttk.TTkColor.fg("#7F452B")
                )

                self.hboxlayoutGame.addWidget(widget=gamelabel, col=y + 1, row=x * 2)
                self.pinArrayGameLabels[x][y] = gamelabel
                # GameScreen.logging(f"added 1 hole at  {y}  \t {x*2}")

                evallabel = TTkLabel(text=GameScreen.circle)
                evallabel.style()["default"]["color"] = GameScreen.backgroundColorEval + GameScreen.holeColorEval

                self.hboxLayoutEval.addWidget(evallabel, col=y + 1, row=x * 2)
                self.pinArrayEvalLabels[x][y] = evallabel

            self.hboxlayoutGame.addWidget(spacerlabelgame, col=0, colspan=5, row=x * 2 + 1)
            # GameScreen.logging(f"added 1 spacer at 0 \t  {x+1}")

            self.hboxLayoutEval.addWidget(spacerlabeleval, col=0, colspan=5, row=x * 2 + 1)
            # GameScreen.logging(f"added 1 spacer at 0 \t  {x+1}")

        if role == "maker":
            self.initMaker(savedGame)
        if role == "breaker":
            self.initBreaker(savedGame)

    def keyCallBack(self, kevt: TTkKeyEvent):
        if kevt is not None:
            if kevt.key == "k":
                # logging("passed key check")
                self.manager.quit()
            else:
                self.evalInput(kevt)

    def evalInput(self, kevt: TTkKeyEvent):
        if kevt.key == TTkK.Key_Space:
            pass
        if kevt.key == TTkK.Key_Escape:
            self.manager.gotopause()
        if self.inputlock:
            return
        if kevt.key == TTkK.Key_Backspace:
            self.removePin()
        if kevt.key == TTkK.Key_Enter:
            self.send()
        if kevt.key in self.validcolors:
            self.placePin(int(kevt.key))
            # GameScreen.logging(f"current column: {self.currentColumn}")

    def placePin(self, color: int):
        raise NotImplementedError("this should never be called, if it does initialization went wrong")

    def placeGamepin(self, color: int):
        if self.currentColumn == self.BORDCOLUMNS:
            return
        if self.currentColumn < self.BORDCOLUMNS:
            GameScreen.logging(f"placing pin at {self.currentRow}:{self.currentColumn}")
            self.pinArrayGameLabels[self.currentRow][self.currentColumn].setColor(
                self.evalColor(color) + GameScreen.backgroundColorGameboard
            )
            self.pinArrayGame[self.currentRow][self.currentColumn] = color
            self.currentColumn += 1
            if self.currentColumn != self.BORDCOLUMNS:
                self.pinArrayGameLabels[self.currentRow][self.currentColumn].setColor(
                    GameScreen.backgroundColorGameboard + GameScreen.holeColorGameboard + ttk.TTkColor.BLINKING
                )
        GameScreen.logging(f"current gameBoard state: {self.pinArrayGame}")

    def placeEvalpin(self, color: int):
        if color not in [7, 8]:
            return
        if self.currentColumn == self.BORDCOLUMNS:
            return
        if self.currentColumn < self.BORDCOLUMNS:
            # GameScreen.logging(f"placing pin at {self.currentRow}:{self.currentColumn}")
            self.pinArrayEvalLabels[self.currentRow][self.currentColumn].setColor(
                self.evalColor(color) + GameScreen.backgroundColorEval
            )
            self.pinArrayEval[self.currentRow][self.currentColumn] = color
            self.currentColumn += 1
            if self.currentColumn != self.BORDCOLUMNS:
                self.pinArrayEvalLabels[self.currentRow][self.currentColumn].setColor(
                    GameScreen.backgroundColorEval + GameScreen.holeColorEval + ttk.TTkColor.BLINKING
                )
        GameScreen.logging(f"current evalBoard state: {self.pinArrayEval}")

    def send(self):
        raise NotImplementedError(
            "this should never be called, it should be overwritten, if it does initialization went wrong"
        )

    def sendEval(self):
        # TODO: implement connection to backend here
        evalRow: list[int] = self.pinArrayEval[self.currentRow]
        isSolved = False
        evaluation = [x for x in evalRow if x==8]
        if len(evalRow) == len(evaluation):
            isSolved = True
        
        if isSolved:
            self.manager.gotowinorlose(False)

        self.inputlock = True
        self.manager.feedback(evalRow)
        self.nextRow()
        # self.nextRow()

    def sendGuess(self):
        # TODO: implement connection to backend here
        guessRow: list[int] = self.pinArrayGame[self.currentRow]
        self.inputlock = True
        self.manager.guess(guessRow)
        # self.nextRow()

    def receiveGuess(self, guess: list[int]):
        for i in range(len(guess)):
            self.pinArrayGameLabels[self.currentRow][i].setColor(
                self.evalColor(guess[i]) + GameScreen.backgroundColorGameboard
            )
            self.pinArrayGame[self.currentRow][i] = guess[i]
        self.inputlock = False

    def receiveEvaluation(self, eval: list[int]):
        for i in range(len(eval)):
            self.pinArrayEvalLabels[self.currentRow][i].setColor(
                self.evalColor(eval[i]) + GameScreen.backgroundColorEval
            )
            self.pinArrayEval[self.currentRow][i] = eval[i]
        self.inputlock = False
        self.nextRow()

    def removePin(self):
        raise NotImplementedError("this should never be called, if it does initialization went wrong")

    def removePinBreaker(self):
        # GameScreen.logging(f"removing pin at {self.currentRow}:{self.currentColumn}")
        if self.currentColumn == self.BORDCOLUMNS:
            self.currentColumn -= 1
            self.pinArrayGame[self.currentRow][self.currentColumn] = 0
            self.pinArrayGameLabels[self.currentRow][self.currentColumn].setColor(
                GameScreen.backgroundColorGameboard + GameScreen.holeColorGameboard + ttk.TTkColor.BLINKING
            )
            return

        if self.currentColumn != 0:
            self.pinArrayGameLabels[self.currentRow][self.currentColumn].setColor(
                GameScreen.backgroundColorGameboard + GameScreen.holeColorGameboard
            )

            self.currentColumn -= 1
            self.pinArrayGame[self.currentRow][self.currentColumn] = 0

            self.pinArrayGameLabels[self.currentRow][self.currentColumn].setColor(
                GameScreen.backgroundColorGameboard + GameScreen.holeColorGameboard + ttk.TTkColor.BLINKING
            )
        GameScreen.logging(f"current gameBoard state: {self.pinArrayGame}")

    def removePinMaker(self):
        # GameScreen.logging(f"removing pin at {self.currentRow}:{self.currentColumn}")
        if self.currentColumn == self.BORDCOLUMNS:
            self.currentColumn -= 1
            self.pinArrayEval[self.currentRow][self.currentColumn] = 0
            self.pinArrayEvalLabels[self.currentRow][self.currentColumn].setColor(
                GameScreen.backgroundColorEval + GameScreen.holeColorEval + ttk.TTkColor.BLINKING
            )
            return

        if self.currentColumn != 0:
            self.pinArrayEvalLabels[self.currentRow][self.currentColumn].setColor(
                GameScreen.backgroundColorEval + GameScreen.holeColorEval
            )

            self.currentColumn -= 1
            self.pinArrayEval[self.currentRow][self.currentColumn] = 0
            self.pinArrayEvalLabels[self.currentRow][self.currentColumn].setColor(
                GameScreen.backgroundColorEval + GameScreen.holeColorEval + ttk.TTkColor.BLINKING
            )
        GameScreen.logging(f"current evalBoard state: {self.pinArrayEval}")

    def quitGame(self):
        pass

    def evalColor(self, color: int) -> ttk.TTkColor:
        # GameScreen.logging(f"evalColor called with {Pin(color).name!r}")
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
        if self.currentRow == 0:
            return
        if self.currentColumn != self.BORDCOLUMNS:
            return
        self.currentRow -= 1
        self.currentColumn = 0
        self.pinArrayGameLabels[self.currentRow][self.currentColumn].setColor(
            GameScreen.backgroundColorGameboard + GameScreen.holeColorGameboard + ttk.TTkColor.BLINKING
        )

    def nextRowMaker(self):
        if self.currentRow == GameScreen.BORDROWS - 1:
            return
        if self.currentColumn != self.BORDCOLUMNS:
            self.pinArrayEvalLabels[self.currentRow][self.currentColumn].setColor(
                GameScreen.backgroundColorEval + GameScreen.holeColorEval
            )

        self.currentRow += 1
        self.currentColumn = 0

        self.pinArrayEvalLabels[self.currentRow][self.currentColumn].setColor(
            GameScreen.backgroundColorEval + GameScreen.holeColorEval + ttk.TTkColor.BLINKING
        )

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
