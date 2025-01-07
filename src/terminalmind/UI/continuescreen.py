# pyright:basic
from typing import Any
from TermTk.TTkCore.ttk import TTkKeyEvent
from terminalmind.UI.abstractscreen import AbstractScreen
import TermTk as ttk
from TermTk import TTkLabel, TTkVBoxLayout
from terminalmind.UI.uimanager import UIManager
import terminalmind.UI.l10n as l10n


class ContinueScreen(AbstractScreen):
    vboxlayout = TTkVBoxLayout()

    continueAscii = l10n._("""
    ╔═╗╔═╗╔╗╔╔╦╗╦╔╗╔╦ ╦╔═╗  ╔═╗╔═╗╦  ╦╔═╗
    ║  ║ ║║║║ ║ ║║║║║ ║║╣   ╚═╗╠═╣╚╗╔╝║╣ 
    ╚═╝╚═╝╝╚╝ ╩ ╩╝╚╝╚═╝╚═╝  ╚═╝╩ ╩ ╚╝ ╚═╝
    """)

    newAscii = l10n._("""
    ╔═╗╔╦╗╔═╗╦═╗╔╦╗  ╔═╗╔╗╔╔═╗╦ ╦
    ╚═╗ ║ ╠═╣╠╦╝ ║   ╠═╣║║║║╣ ║║║
    ╚═╝ ╩ ╩ ╩╩╚═ ╩   ╩ ╩╝╚╝╚═╝╚╩╝
    """)

    LogoAscii: str = """
  ████████╗███████╗██████╗ ███╗   ███╗██╗███╗   ██╗ █████╗ ██╗     ███╗   ███╗██╗███╗   ██╗██████╗ 
  ╚══██╔══╝██╔════╝██╔══██╗████╗ ████║██║████╗  ██║██╔══██╗██║     ████╗ ████║██║████╗  ██║██╔══██╗
     ██║   █████╗  ██████╔╝██╔████╔██║██║██╔██╗ ██║███████║██║     ██╔████╔██║██║██╔██╗ ██║██║  ██║
     ██║   ██╔══╝  ██╔══██╗██║╚██╔╝██║██║██║╚██╗██║██╔══██║██║     ██║╚██╔╝██║██║██║╚██╗██║██║  ██║
     ██║   ███████╗██║  ██║██║ ╚═╝ ██║██║██║ ╚████║██║  ██║███████╗██║ ╚═╝ ██║██║██║ ╚████║██████╔╝
     ╚═╝   ╚══════╝╚═╝  ╚═╝╚═╝     ╚═╝╚═╝╚═╝  ╚═══╝╚═╝  ╚═╝╚══════╝╚═╝     ╚═╝╚═╝╚═╝  ╚═══╝╚═════╝ 

  """

    continueLabel = TTkLabel(text=continueAscii)  # 1 #pyright:ignore
    continueLabel.setColor(ttk.TTkColor.fg("#f1162d"))  # pyright:ignore
    newLabel = TTkLabel(text=newAscii)  # 0 #pyright:ignore
    logoLabel: TTkLabel = TTkLabel(text=LogoAscii)  # pyright:ignore

    # vboxlayout.addWidget(continueLabel)
    # vboxlayout.addWidget(newLabel)

    labelArray = [continueLabel, newLabel]
    position = 0

    def __init__(self, UIManager: UIManager):
        self.UIManager = UIManager

    @staticmethod
    def logging(text: Any):
        with open("logContinueScreen.txt", "a") as file:
            file.write(text.__str__())
            file.write("\n")

    def keyCallBack(self, kevt: TTkKeyEvent):
        if kevt is not None:
            if kevt.type == ttk.TTkK.Character:
                if kevt.key == "k":
                    self.UIManager.quit()

    def getScreen(self):
        widgetArray = [
            ContinueScreen.logoLabel,
            ContinueScreen.continueLabel,
            ContinueScreen.newLabel,
        ]
        return ContinueScreen.vboxlayout, widgetArray, self.keyCallBack
