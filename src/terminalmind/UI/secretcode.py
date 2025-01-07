# pyright:standard
# pyright:reportArgumentType=false
from typing import Any
from TermTk.TTkCore.ttk import TTkKeyEvent
from terminalmind.UI.abstractmanager import AbstractManager
from terminalmind.UI.abstractscreen import AbstractScreen
import TermTk as ttk
from TermTk import TTkFrame, TTkHBoxLayout, TTkLabel, TTkString, TTkVBoxLayout, TTkWidget
from TermTk import TTkK

from terminalmind.board.pin import Pin
import terminalmind.UI.l10n as l10n


class SecretCode(AbstractScreen):
    vboxlayout = TTkHBoxLayout()

    enterCodeAscii = l10n._("""
    ╔╦╗╔═╗╦╔═╔═╗  ╦ ╦╔═╗╦ ╦╦═╗  ╔═╗╔═╗╔╦╗╔═╗
    ║║║╠═╣╠╩╗║╣   ╚╦╝║ ║║ ║╠╦╝  ║  ║ ║ ║║║╣ 
    ╩ ╩╩ ╩╩ ╩╚═╝   ╩ ╚═╝╚═╝╩╚═  ╚═╝╚═╝═╩╝╚═╝
    """)

    LogoAscii: str = """
  ████████╗███████╗██████╗ ███╗   ███╗██╗███╗   ██╗ █████╗ ██╗     ███╗   ███╗██╗███╗   ██╗██████╗ 
  ╚══██╔══╝██╔════╝██╔══██╗████╗ ████║██║████╗  ██║██╔══██╗██║     ████╗ ████║██║████╗  ██║██╔══██╗
     ██║   █████╗  ██████╔╝██╔████╔██║██║██╔██╗ ██║███████║██║     ██╔████╔██║██║██╔██╗ ██║██║  ██║
     ██║   ██╔══╝  ██╔══██╗██║╚██╔╝██║██║██║╚██╗██║██╔══██║██║     ██║╚██╔╝██║██║██║╚██╗██║██║  ██║
     ██║   ███████╗██║  ██║██║ ╚═╝ ██║██║██║ ╚████║██║  ██║███████╗██║ ╚═╝ ██║██║██║ ╚████║██████╔╝
     ╚═╝   ╚══════╝╚═╝  ╚═╝╚═╝     ╚═╝╚═╝╚═╝  ╚═══╝╚═╝  ╚═╝╚══════╝╚═╝     ╚═╝╚═╝╚═╝  ╚═══╝╚═════╝ 

  """

    enterCodeLabel = TTkLabel(text=enterCodeAscii)
    # enterCodeLabel.setColor(ttk.TTkColor.fg("#000000") + ttk.TTkColor.bg("#B7643E"))  # pyright:ignore
    enterCodeLabel.setAlignment(TTkK.CENTER_ALIGN)
    # continueLabel.setColor(ttk.TTkColor.fg("#f1162d"))
    codeLabel = TTkLabel()  # 0
    codeLabel.setAlignment(TTkK.CENTER_ALIGN)
    # codeLabel.setColor(ttk.TTkColor.bg("#B7643E"))
    logoLabel: TTkLabel = TTkLabel(text=LogoAscii)
    logoLabel.setAlignment(TTkK.CENTER_ALIGN)

    helpframetitle = "Help"
    helpframe = TTkFrame(title=helpframetitle)
    helpframe.setLayout(TTkVBoxLayout())

    inputframe = TTkFrame(border=False)
    inputframe.setLayout(TTkVBoxLayout())
    inputframe.addWidget(enterCodeLabel)
    # inputframe.addWidget(codeLabel)

    codehbox = TTkHBoxLayout()
    inputframe.layout().addItem(codehbox)
    inputframe.layout().addItem(TTkHBoxLayout())
    inputframe.layout().addItem(TTkHBoxLayout())
    inputframe.layout().addItem(TTkHBoxLayout())
    inputframe.layout().addItem(TTkHBoxLayout())
    inputframe.layout().addItem(TTkHBoxLayout())
    inputframe.layout().addItem(TTkHBoxLayout())
    inputframe.layout().addItem(TTkHBoxLayout())

    # inputframe.layout().addItem(fillhbox2)

    # inputframe.style()["default"]["fillColor"] = ttk.TTkColor.bg("#B7643E")

    NUMBER_1_RED_TEXT = l10n._("1 -> Red\n")
    NUMBER_2_GREEN_TEXT = l10n._("2 -> Green\n")
    NUMBER_3_YELLOW_TEXT = l10n._("3 -> Yellow\n")
    NUMBER_4_BLUE_TEXT = l10n._("4 -> Blue\n")
    NUMBER_5_ORANGE_TEXT = l10n._("5 -> Orange\n")
    NUMBER_6_BROWN_TEXT = l10n._("6 -> Brown\n")
    NUMBER_7_WHITE_TEXT = l10n._("7 -> White\n")
    NUMBER_8_BLACK_TEXT = l10n._("8 -> Black\n")

    helpTextArray = [
        NUMBER_1_RED_TEXT,
        NUMBER_2_GREEN_TEXT,
        NUMBER_3_YELLOW_TEXT,
        NUMBER_4_BLUE_TEXT,
        NUMBER_5_ORANGE_TEXT,
        NUMBER_6_BROWN_TEXT,
        NUMBER_7_WHITE_TEXT,
        NUMBER_8_BLACK_TEXT,
    ]

    # vboxlayout.addWidget(continueLabel)
    # vboxlayout.addWidget(newLabel)
    circle: TTkString = TTkString("⬤")
    emptycircle: TTkString = TTkString("◯")
    emptycircleLabel = TTkLabel(text=emptycircle, alignment=TTkK.CENTER_ALIGN)
    codehbox.addWidget(emptycircleLabel)

    def __init__(self, UIManager: AbstractManager, codelength: int, colorlength: int):
        self.ui_manager = UIManager
        self.codelength = codelength
        self.colorlength = colorlength
        self.validcolors = [str(i) for i in range(1, colorlength + 1)]
        self.labelArray = [self.emptycircleLabel]
        self.secret: list[int] = []

        self.initHelpText()

    @staticmethod
    def logging(text: Any):
        with open("logSecretCode.txt", "a", encoding="utf-8") as file:
            file.write(text.__str__())
            file.write("\n")

    def initHelpText(self):
        for i in range(self.colorlength):
            self.helpframe.addWidget(TTkLabel(text=self.helpTextArray[i]))

    def keyCallBack(self, kevt: TTkKeyEvent):
        if kevt is not None:
            SecretCode.logging(f"length of labelArray {self.labelArray.__len__()}")
            if kevt.key == "k":
                self.ui_manager.quit()
            elif kevt.key in self.validcolors:
                # SecretCode.logging(f"keyCallBack called with {kevt.key}")
                if self.labelArray.__len__() >= self.codelength + 1:
                    return
                if self.labelArray.__len__() == 1:
                    self.labelArray[0].hide()
                newlabel = TTkLabel(text=self.circle)
                newlabel.setAlignment(TTkK.CENTER_ALIGN)
                newlabel.setColor(
                    self.evalColor(int(kevt.key))  # + ttk.TTkColor.bg("#B7643E")
                )
                self.labelArray.append(newlabel)
                self.codehbox.addWidget(newlabel)
                self.secret.append(int(kevt.key))
            if kevt.key == TTkK.Key_Backspace:
                if self.labelArray.__len__() > 1:
                    SecretCode.logging("backspace called")
                    removedlabel: TTkLabel = self.labelArray.pop()

                    removedlabel.hide()
                    self.secret.pop()
                    SecretCode.logging(f"codehbox.children BEFORE: {self.codehbox.children()}")
                    self.codehbox.removeWidget(removedlabel)
                    SecretCode.logging(f"codehbox.children AFTER: {self.codehbox.children()}")
                    if self.labelArray.__len__() == 1:
                        self.labelArray[0].show()
                    # for label in self.labelArray:
                    #   self.codehbox.addWidget(label)
                    # self.inputframe.layout().removeItem(label)
            if kevt.key == TTkK.Key_Enter:
                if len(self.labelArray) == self.codelength + 1:
                    self.ui_manager.gotogamefromsecret(self.secret)

    def evalColor(self, color: int) -> ttk.TTkColor:
        # gameScreen.logging(f"evalColor called with {Pin(color).name!r}")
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
                return ttk.TTkColor.fg("#7A7A7A")  # pyright:ignore

    def getScreen(self):
        widgetArray: list[TTkWidget] = [
            self.helpframe,
            self.inputframe,
        ]
        return self.vboxlayout, widgetArray, self.keyCallBack
