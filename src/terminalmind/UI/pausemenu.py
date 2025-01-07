# pyright:basic
from typing import AbstractSet, Any
from TermTk.TTkCore.ttk import TTkKeyEvent
from terminalmind.UI.abstractmanager import AbstractManager
from terminalmind.UI.abstractscreen import AbstractScreen
import TermTk as ttk
from TermTk import TTkLabel, TTkVBoxLayout, TTkWidget
import terminalmind.UI.l10n as l10n


class PauseScreen(AbstractScreen):
    vboxlayout = TTkVBoxLayout()

    saveandquitAscii = l10n._("""
    ╔═╗╔═╗╦  ╦╔═╗   ┬   ╔═╗ ╦ ╦╦╔╦╗
    ╚═╗╠═╣╚╗╔╝║╣   ┌┼─  ║═╬╗║ ║║ ║ 
    ╚═╝╩ ╩ ╚╝ ╚═╝  └┘   ╚═╝╚╚═╝╩ ╩ 
    """)

    quitAscii = l10n._("""
    ╔═╗ ╦ ╦╦╔╦╗
    ║═╬╗║ ║║ ║ 
    ╚═╝╚╚═╝╩ ╩ 
    """)

    resumeAscii = l10n._("""
    ╦═╗╔═╗╔═╗╦ ╦╔╦╗╔═╗
    ╠╦╝║╣ ╚═╗║ ║║║║║╣ 
    ╩╚═╚═╝╚═╝╚═╝╩ ╩╚═╝
    """)

    LogoAscii: str = """
  ████████╗███████╗██████╗ ███╗   ███╗██╗███╗   ██╗ █████╗ ██╗     ███╗   ███╗██╗███╗   ██╗██████╗ 
  ╚══██╔══╝██╔════╝██╔══██╗████╗ ████║██║████╗  ██║██╔══██╗██║     ████╗ ████║██║████╗  ██║██╔══██╗
     ██║   █████╗  ██████╔╝██╔████╔██║██║██╔██╗ ██║███████║██║     ██╔████╔██║██║██╔██╗ ██║██║  ██║
     ██║   ██╔══╝  ██╔══██╗██║╚██╔╝██║██║██║╚██╗██║██╔══██║██║     ██║╚██╔╝██║██║██║╚██╗██║██║  ██║
     ██║   ███████╗██║  ██║██║ ╚═╝ ██║██║██║ ╚████║██║  ██║███████╗██║ ╚═╝ ██║██║██║ ╚████║██████╔╝
     ╚═╝   ╚══════╝╚═╝  ╚═╝╚═╝     ╚═╝╚═╝╚═╝  ╚═══╝╚═╝  ╚═╝╚══════╝╚═╝     ╚═╝╚═╝╚═╝  ╚═══╝╚═════╝ 

    """

    resumeLabel = TTkLabel(text=resumeAscii)  # 0 #pyright:ignore
    resumeLabel.setColor(ttk.TTkColor.fg("#f1162d"))  # pyright:ignore
    saveandquitLabel = TTkLabel(text=saveandquitAscii)  # 1 # pyright:ignore
    quitLabel = TTkLabel(text=quitAscii)  # 2 # pyright:ignore
    logoLabel: TTkLabel = TTkLabel(text=LogoAscii)  # pyright:ignore

    labelArray = [resumeLabel, saveandquitLabel, quitLabel]
    position = 0

    def __init__(self, UIManager: AbstractManager):
        self.UIManager = UIManager

    @staticmethod
    def logging(text: Any):
        with open("logPauseScreen.txt", "a") as file:
            file.write(text.__str__())
            file.write("\n")

    def keyCallBack(self, kevt: TTkKeyEvent):
        if kevt is not None:
            if kevt.type == ttk.TTkK.Character:
                if kevt.key == "k":
                    self.UIManager.quit()

            match kevt.key:
                case ttk.TTkK.Key_Down:
                    PauseScreen.logging("down")
                    if PauseScreen.position < 2:
                        PauseScreen.position += 1

                case ttk.TTkK.Key_Up:
                    if PauseScreen.position > 0:
                        PauseScreen.position -= 1

                case ttk.TTkK.Key_Enter:
                    if PauseScreen.position == 0:
                        self.UIManager.resumeGame()
                    elif PauseScreen.position == 1:
                        self.UIManager.quit()
                    elif PauseScreen.position == 2:
                        self.UIManager.quit()

            for label in PauseScreen.labelArray:
                label.setColor(ttk.TTkColor.RST)
            PauseScreen.labelArray[PauseScreen.position].setColor(
                ttk.TTkColor.fg("#f1162d")
            )

    def getScreen(self):
        widgetArray:list[TTkWidget] = [
            PauseScreen.logoLabel,
            PauseScreen.resumeLabel,
            PauseScreen.saveandquitLabel,
            PauseScreen.quitLabel,
        ]
        return PauseScreen.vboxlayout, widgetArray, self.keyCallBack
