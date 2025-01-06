# pyright:standard
from typing import Any
from TermTk.TTkCore.ttk import TTkKeyEvent
from terminalmind.UI.abstractscreen import AbstractScreen
import TermTk as ttk
from TermTk import TTkLabel, TTkVBoxLayout, TTkWidget

from terminalmind.UI.uimanager import UIManager


class NetworkScreen(AbstractScreen):
    vboxlayout = TTkVBoxLayout()

    onlineAscii = """
    ╔═╗╦  ╔═╗╦ ╦  ╔═╗╔╗╔╦  ╦╔╗╔╔═╗
    ╠═╝║  ╠═╣╚╦╝  ║ ║║║║║  ║║║║║╣ 
    ╩  ╩═╝╩ ╩ ╩   ╚═╝╝╚╝╩═╝╩╝╚╝╚═╝
    """

    offlineAscii = """
    ╔═╗╦  ╔═╗╦ ╦  ╔═╗╔═╗╔═╗╦  ╦╔╗╔╔═╗
    ╠═╝║  ╠═╣╚╦╝  ║ ║╠╣ ╠╣ ║  ║║║║║╣ 
    ╩  ╩═╝╩ ╩ ╩   ╚═╝╚  ╚  ╩═╝╩╝╚╝╚═╝
    """

    LogoAscii: str = """
  ████████╗███████╗██████╗ ███╗   ███╗██╗███╗   ██╗ █████╗ ██╗     ███╗   ███╗██╗███╗   ██╗██████╗ 
  ╚══██╔══╝██╔════╝██╔══██╗████╗ ████║██║████╗  ██║██╔══██╗██║     ████╗ ████║██║████╗  ██║██╔══██╗
     ██║   █████╗  ██████╔╝██╔████╔██║██║██╔██╗ ██║███████║██║     ██╔████╔██║██║██╔██╗ ██║██║  ██║
     ██║   ██╔══╝  ██╔══██╗██║╚██╔╝██║██║██║╚██╗██║██╔══██║██║     ██║╚██╔╝██║██║██║╚██╗██║██║  ██║
     ██║   ███████╗██║  ██║██║ ╚═╝ ██║██║██║ ╚████║██║  ██║███████╗██║ ╚═╝ ██║██║██║ ╚████║██████╔╝
     ╚═╝   ╚══════╝╚═╝  ╚═╝╚═╝     ╚═╝╚═╝╚═╝  ╚═══╝╚═╝  ╚═╝╚══════╝╚═╝     ╚═╝╚═╝╚═╝  ╚═══╝╚═════╝ 

    """

    onlineLabel = TTkLabel(text=onlineAscii)  # 1 # pyright:ignore
    onlineLabel.setColor(ttk.TTkColor.fg("#f1162d"))  # pyright:ignore
    offlineLabel = TTkLabel(text=offlineAscii)  # 0 # pyright:ignore
    logoLabel: TTkLabel = TTkLabel(text=LogoAscii)  # pyright:ignore

    labelArray = [onlineLabel, offlineLabel]

    # vboxlayout.addWidget(continueLabel)
    # vboxlayout.addWidget(newLabel)

    labelArray = [onlineLabel, offlineLabel]
    position = 0

    def __init__(self, UIManager: UIManager):
        self.UIManager = UIManager

    @staticmethod
    def logging(text: Any):
        with open("logNetworkScreen.txt", "a") as file:
            file.write(text.__str__())
            file.write("\n")

    def keyCallBack(self, kevt: TTkKeyEvent):
        if kevt is not None:
            if kevt.type == ttk.TTkK.Character:
                if kevt.key == "k":
                    self.UIManager.quit()

    def getScreen(self):
        widgetArray: list[TTkWidget] = [
            NetworkScreen.logoLabel,
            NetworkScreen.onlineLabel,
            NetworkScreen.offlineLabel,
        ]
        return NetworkScreen.vboxlayout, widgetArray, self.keyCallBack
