# pyright:basic
from typing import Callable, Any
from TermTk.TTkCore.ttk import TTkKeyEvent
from TermTk.TTkWidgets import TTkWidget
import TermTk as ttk
from TermTk import TTkInput, TTkTerm


# import terminalmind.UI.titlescreen as titlescreen
from TermTk import TTkLayout
from terminalmind.UI.chooseamountscreen import ChooseAmountScreen
from terminalmind.UI.computerorhumanscreen import ComputerOrHumanScreen
from terminalmind.UI.gamescreen import GameScreen
from terminalmind.UI.namescreen import NameScreen
from terminalmind.UI.networkinputscreen import NetworkInputScreen
from terminalmind.UI.networkscreen import NetworkScreen
from terminalmind.UI.pausemenu import PauseScreen
from terminalmind.UI.secretcode import SecretCode
from terminalmind.UI.titlescreen import TitleScreen
from terminalmind.UI.abstractmanager import AbstractManager
from terminalmind.UI.winlose import WinLose


class UIManager(AbstractManager):
    # TODO: instantiate all classes because it doesnt make a difference anyway but looks nicer

    root: ttk.TTk
    keycallbackFunc: Callable
    currentGame: GameScreen = None  # pyright:ignore
    titleScreen: TitleScreen
    uiman: "UIManager"

    def __init__(
        self,
        startGameCallback: Callable[[int, int, str | None, int | None, str | None, str | None, str | None], None],
        inputFeedbackCallback: Callable[[list[int]], None],
        inputGuessCallback: Callable[[list[int]], None],
        savedgameexists: bool = False,
    ) -> None:
        self.startGameCallback = startGameCallback
        self.inputFeedbackCallback = inputFeedbackCallback
        self.inputGuessCallback = inputGuessCallback

        self.root = ttk.TTk()
        self.keycallbackFunc = Callable
        # init all screens here
        self.savedgamexsists = savedgameexists
        self.networkscreen = NetworkScreen(self, False)
        self.chooseamountscreen = ChooseAmountScreen(self)
        self.namescreen = NameScreen(self)
        self.pause = PauseScreen(self)
        self.name = ""
        self.colorAmount = 8
        self.positionAmount = 5
        self.role = ""
        self.player: str | None = None
        self.ip: str | None = None
        self.port: int | None = None
        UIManager.uiman = self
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

    def load(self):
        pass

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
        self.networkscreen = NetworkScreen(self, self.savedgamexsists)
        TTkInput.init()

        TTkInput.close()
        TTkTerm.setEcho(True)

        screenReturn: tuple[TTkLayout, list[TTkWidget], Callable[[TTkKeyEvent], None]] = self.networkscreen.getScreen()
        self.root.setLayout(screenReturn[0])
        returnedWidgets: list[TTkWidget] = screenReturn[1]
        for widget in returnedWidgets:
            self.root.addWidget(widget)

        # UIManager.logging(screenReturn[2])
        self.keycallbackFunc = screenReturn[2]
        TTkInput.inputEvent.connect(self.keycallbackFunc)

        self.root.mainloop() 

    def receiveEvaluation(self, eval: list[int]) -> None:
        UIManager.logging(f"received evaluation {eval}")
        self.currentGame.receiveEvaluation(eval)

    def receiveGuess(self, guess: list[int]) -> None:
        UIManager.logging(f"received guess {guess}")
        self.currentGame.receiveGuess(guess)

    def resumeGame(self):
        self.evalNextScreen(self.currentGame.getScreen())

    def gototitle(self):
        self.titleScreen = TitleScreen(self)
        self.evalNextScreen(self.titleScreen.getScreen())

    def gotoname(self):
        self.namescreen = NameScreen(self)
        self.evalNextScreen(self.namescreen.getScreen())

    def gotontinput(self, name: str):
        self.networkinputscreen = NetworkInputScreen(self)
        self.evalNextScreen(self.networkinputscreen.getScreen())

    def gotocpuorhuman(self, ip: str, port: int):
        self.role = "breaker"
        self.cpuvhuman = ComputerOrHumanScreen(self)
        self.ip = ip
        self.port = port
        self.evalNextScreen(self.cpuvhuman.getScreen())

    def gotochooseamountonline(self, player: str):
        self.player = player
        self.chooseamount = ChooseAmountScreen(self)
        self.evalNextScreen(self.chooseamount.getScreen())

    def gotochooseamountoffline(self, role: str):
        self.role = role
        self.chooseamount = ChooseAmountScreen(self)
        self.evalNextScreen(self.chooseamount.getScreen())

    def gotopause(self):
        self.evalNextScreen(self.pause.getScreen())

    def gotosecret(self, maxPositions: int, maxColors: int):
        self.maxPositions = maxPositions
        self.maxColors = maxColors
        self.secretcode = SecretCode(self, maxPositions, maxColors)
        self.evalNextScreen(self.secretcode.getScreen())

    def gotowinorlose(self, win: bool):
        self.winorlose = WinLose(self, win)
        self.evalNextScreen(self.winorlose.getScreen())

    def gotogamefromsecret(self, secret: list[int]):
        self.secret = secret
        self.gotogame("maker", self.maxPositions, self.maxColors)

    def gotofromchooseamount(self, codelenght: int, maxcolors: int):
        self.colorAmount = maxcolors
        self.codelenght = codelenght
        if self.role == "breaker":
            self.gotogame("breaker", codelenght, maxcolors)
        elif self.role == "maker":
            self.gotosecret(codelenght, maxcolors)

    def gotogame(self, role: str, maxPositions: int, maxColors: int):
        if role == "breaker":
            UIManager.currentGame = GameScreen(
                role="breaker", manager=self, maxPositions=maxPositions, maxColors=maxColors
            )

        elif role == "maker":
            UIManager.currentGame = GameScreen(
                role="maker", manager=self, maxPositions=maxPositions, maxColors=maxColors
            )

        self.startGameCallback(maxPositions, maxColors, self.ip, self.port, self.name, self.player, self.role)
        self.evalNextScreen(UIManager.currentGame.getScreen())

    def feedback(self, feedback: list[int]):
        self.inputFeedbackCallback(feedback)

    def guess(self, guess: list[int]):
        self.inputGuessCallback(guess)
