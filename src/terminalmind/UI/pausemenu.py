# pyright:basic
from typing import Any
from TermTk.TTkCore.ttk import TTkKeyEvent
from terminalmind.UI.abstractscreen import AbstractScreen
import TermTk as ttk
from TermTk import TTkLabel, TTkVBoxLayout
from terminalmind.UI.uimanager import UIManager
from terminalmind.UI.l10n import _


class PauseScreen(AbstractScreen):
    vboxlayout = TTkVBoxLayout()

    saveandquitAscii = _("""
    ╔═╗╔═╗╦  ╦╔═╗   ┬   ╔═╗ ╦ ╦╦╔╦╗
    ╚═╗╠═╣╚╗╔╝║╣   ┌┼─  ║═╬╗║ ║║ ║ 
    ╚═╝╩ ╩ ╚╝ ╚═╝  └┘   ╚═╝╚╚═╝╩ ╩ 
    """)

    quitAscii = _("""
    ╔═╗ ╦ ╦╦╔╦╗
    ║═╬╗║ ║║ ║ 
    ╚═╝╚╚═╝╩ ╩ 
    """)

    resumeAscii = _("""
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

    def __init__(self, UIManager: UIManager):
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

    def getScreen(self):
        widgetArray = [
            PauseScreen.logoLabel,
            PauseScreen.resumeLabel,
            PauseScreen.saveandquitLabel,
            PauseScreen.quitLabel,
        ]
        return PauseScreen.vboxlayout, widgetArray, self.keyCallBack
