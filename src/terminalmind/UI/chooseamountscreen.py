# pyright:basic
from typing import Any
from TermTk.TTkCore.ttk import TTkKeyEvent
from terminalmind.UI.abstractmanager import AbstractManager
from terminalmind.UI.abstractscreen import AbstractScreen
import TermTk as ttk
from TermTk import TTkGridLayout, TTkLabel
from TermTk import TTkK
import terminalmind.UI.l10n as l10n


class ChooseAmountScreen(AbstractScreen):
    gridlayout = TTkGridLayout()

    codeLengthAscii = l10n._("""
    ╔═╗╔═╗╔╦╗╔═╗  ╦  ╔═╗╔╗╔╔═╗╔╦╗╦ ╦
    ║  ║ ║ ║║║╣   ║  ║╣ ║║║║ ╦ ║ ╠═╣
    ╚═╝╚═╝═╩╝╚═╝  ╩═╝╚═╝╝╚╝╚═╝ ╩ ╩ ╩
    """)

    amountColorsAscii = l10n._("""
    ╔═╗╔╦╗╔═╗╦ ╦╔╗╔╔╦╗  ╔═╗╔═╗╦  ╔═╗╦═╗╔═╗
    ╠═╣║║║║ ║║ ║║║║ ║   ║  ║ ║║  ║ ║╠╦╝╚═╗
    ╩ ╩╩ ╩╚═╝╚═╝╝╚╝ ╩   ╚═╝╚═╝╩═╝╚═╝╩╚═╚═╝
    """)

    LogoAscii: str = """
  ████████╗███████╗██████╗ ███╗   ███╗██╗███╗   ██╗ █████╗ ██╗     ███╗   ███╗██╗███╗   ██╗██████╗ 
  ╚══██╔══╝██╔════╝██╔══██╗████╗ ████║██║████╗  ██║██╔══██╗██║     ████╗ ████║██║████╗  ██║██╔══██╗
     ██║   █████╗  ██████╔╝██╔████╔██║██║██╔██╗ ██║███████║██║     ██╔████╔██║██║██╔██╗ ██║██║  ██║
     ██║   ██╔══╝  ██╔══██╗██║╚██╔╝██║██║██║╚██╗██║██╔══██║██║     ██║╚██╔╝██║██║██║╚██╗██║██║  ██║
     ██║   ███████╗██║  ██║██║ ╚═╝ ██║██║██║ ╚████║██║  ██║███████╗██║ ╚═╝ ██║██║██║ ╚████║██████╔╝
     ╚═╝   ╚══════╝╚═╝  ╚═╝╚═╝     ╚═╝╚═╝╚═╝  ╚═══╝╚═╝  ╚═╝╚══════╝╚═╝     ╚═╝╚═╝╚═╝  ╚═══╝╚═════╝ 

    """

    continueAscii = l10n._("""
    ╔═╗╔╗╔╔╦╗╔═╗╦═╗  ╔╦╗╔═╗  ╔═╗╔═╗╔╗╔╔╦╗╦╔╗╔╦ ╦╔═╗
    ║╣ ║║║ ║ ║╣ ╠╦╝   ║ ║ ║  ║  ║ ║║║║ ║ ║║║║║ ║║╣ 
    ╚═╝╝╚╝ ╩ ╚═╝╩╚═   ╩ ╚═╝  ╚═╝╚═╝╝╚╝ ╩ ╩╝╚╝╚═╝╚═╝
    """)

    codeLengthLabel = TTkLabel(text=codeLengthAscii)  # 1 #pyright:ignore
    codeLengthLabel.setColor(ttk.TTkColor.fg("#f1162d"))  # pyright:ignore
    amountColorsLabel = TTkLabel(text=amountColorsAscii)  # 0 #pyright:ignore
    amountColorsLabel.setAlignment(TTkK.Alignment.CENTER_ALIGN)  # pyright:ignore

    codeLengthNumberLabel = TTkLabel(text="5")  # pyright:ignore
    amountColorsNumberLabel = TTkLabel(text="8")  # pyright:ignore
    amountColorsNumberLabel.setAlignment(TTkK.Alignment.CENTER_ALIGN)  # pyright:ignore

    logoLabel: TTkLabel = TTkLabel(text=LogoAscii)  # pyright:ignore
    continueLabel = TTkLabel(text=continueAscii)  # 1 #pyright:ignore
    # vboxlayout.addWidget(continueLabel)
    # vboxlayout.addWidget(newLabel)

    labelArray = [codeLengthLabel, amountColorsLabel]
    position = 0
    codeLength = 5
    amountColors = 8

    activeLabel = codeLengthLabel
    activeCounter = codeLength

    def __init__(self, UIManager: AbstractManager):
        self.UIManager = UIManager
        self.gridlayout.addWidget(self.logoLabel, row=0, col=0)
        self.gridlayout.addWidget(self.codeLengthLabel, row=2, col=0)
        self.gridlayout.addWidget(self.codeLengthNumberLabel, row=3, col=0)
        self.gridlayout.addWidget(self.amountColorsLabel, row=2, col=5)
        self.gridlayout.addWidget(self.amountColorsNumberLabel, row=3, col=5)
        self.gridlayout.addWidget(self.continueLabel, row=7, col=0)

    @staticmethod
    def logging(text: Any):
        with open("logChooseAmountScreen.txt", "a") as file:
            file.write(text.__str__())
            file.write("\n")

    def keyCallBack(self, kevt: TTkKeyEvent):
        if kevt is not None:
            if kevt.type == ttk.TTkK.Character:
                if kevt.key == "k":
                    self.UIManager.quit()

            match kevt.key:
                case TTkK.Key_Down:
                    if self.activeLabel == self.amountColorsLabel:
                        if self.amountColors > 1:
                            self.amountColors -= 1
                            self.amountColorsNumberLabel.setText(
                                self.amountColors.__str__()  # pyright:ignore
                            )
                    else:
                        if self.codeLength > 1:
                            self.codeLength -= 1
                            self.codeLengthNumberLabel.setText(
                                self.codeLength.__str__()  # pyright:ignore
                            )
                case TTkK.Key_Up:
                    if self.activeLabel == self.codeLengthLabel:
                        if self.codeLength < 9:
                            self.codeLength += 1
                            self.codeLengthNumberLabel.setText(
                                self.codeLength.__str__()  # pyright:ignore
                            )
                    if self.activeLabel == self.amountColorsLabel:
                        if self.amountColors < 8:
                            self.amountColors += 1
                            self.amountColorsNumberLabel.setText(
                                self.amountColors.__str__()  # pyright:ignore
                            )
                case TTkK.Key_Right:
                    if self.activeLabel == self.codeLengthLabel:
                        self.activeLabel = self.amountColorsLabel
                        self.activeCounter = self.amountColors
                        self.codeLengthLabel.setColor(ttk.TTkColor.RST)  # pyright:ignore
                        self.amountColorsLabel.setColor(ttk.TTkColor.fg("#f1162d"))  # pyright:ignore
                case TTkK.Key_Left:
                    if self.activeLabel == self.amountColorsLabel:
                        self.activeLabel = self.codeLengthLabel
                        self.activeCounter = self.codeLength
                        self.amountColorsLabel.setColor(ttk.TTkColor.RST)  # pyright:ignore
                        self.codeLengthLabel.setColor(ttk.TTkColor.fg("#f1162d"))  # pyright:ignore
                case TTkK.Key_Enter:
                    self.UIManager.gotofromchooseamount(self.codeLength, self.amountColors)

    def getScreen(self):
        widgetArray = [
            # ChooseAmountScreen.logoLabel,
            # ChooseAmountScreen.codeLengthLabel,
            # ChooseAmountScreen.amountColorsLabel,
        ]
        return self.gridlayout, widgetArray, self.keyCallBack
