# pyright:standard
from typing import Any
from TermTk.TTkCore.ttk import TTkKeyEvent
from terminalmind.UI.abstractscreen import AbstractScreen
import TermTk as ttk
from TermTk import TTkLabel, TTkVBoxLayout, TTkWidget
from TermTk import TTkK

from terminalmind.UI.abstractmanager import AbstractManager
import terminalmind.UI.l10n as l10n


class NetworkScreen(AbstractScreen):
    vboxlayout = TTkVBoxLayout()

    onlineAscii = l10n._("""
    ╔═╗╦  ╔═╗╦ ╦  ╔═╗╔╗╔╦  ╦╔╗╔╔═╗
    ╠═╝║  ╠═╣╚╦╝  ║ ║║║║║  ║║║║║╣ 
    ╩  ╩═╝╩ ╩ ╩   ╚═╝╝╚╝╩═╝╩╝╚╝╚═╝
    """)

    offlineAscii = l10n._("""
    ╔═╗╦  ╔═╗╦ ╦  ╔═╗╔═╗╔═╗╦  ╦╔╗╔╔═╗
    ╠═╝║  ╠═╣╚╦╝  ║ ║╠╣ ╠╣ ║  ║║║║║╣ 
    ╩  ╩═╝╩ ╩ ╩   ╚═╝╚  ╚  ╩═╝╩╝╚╝╚═╝
    """)

    continueAscii = l10n._("""
    ╔═╗╔═╗╔╗╔╔╦╗╦╔╗╔╦ ╦╔═╗  ╔═╗╔═╗╦  ╦╔═╗
    ║  ║ ║║║║ ║ ║║║║║ ║║╣   ╚═╗╠═╣╚╗╔╝║╣ 
    ╚═╝╚═╝╝╚╝ ╩ ╩╝╚╝╚═╝╚═╝  ╚═╝╩ ╩ ╚╝ ╚═╝
    """)
    QuitAscii: str = l10n._("""
    ╔═╗ ┬ ┬┬┌┬┐
    ║═╬╗│ ││ │ 
    ╚═╝╚└─┘┴ ┴ 
""")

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
    continueLabel = TTkLabel(text=continueAscii)  # pyright:ignore
    labelArray = [onlineLabel, offlineLabel]
    quitLabel = TTkLabel(text=QuitAscii)  # pyright:ignore

    # vboxlayout.addWidget(continueLabel)
    # vboxlayout.addWidget(newLabel)

    labelArray = [onlineLabel, offlineLabel]
    position = 0

    def __init__(self, UIManager: AbstractManager, savedgameexsits: bool):
        self.UIManager = UIManager
        self.savedgameexsits = savedgameexsits
        if savedgameexsits:
            self.labelArray.append(self.continueLabel)
        self.labelArray.append(self.quitLabel)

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

            match kevt.key:
                case TTkK.Key_Down:
                    NetworkScreen.logging("down")
                    if NetworkScreen.position < self.labelArray.__len__() - 1:
                        NetworkScreen.position += 1
                case TTkK.Key_Up:
                    if NetworkScreen.position > 0:
                        NetworkScreen.position -= 1
                case TTkK.Key_Enter:
                    if NetworkScreen.position == 0:
                        pass  # start online here, go to networkinput
                    elif NetworkScreen.position == 1:
                        self.UIManager  # start offline here
                    elif NetworkScreen.position == 2:
                        pass  # load a saved game here

            for label in NetworkScreen.labelArray:
                label.setColor(ttk.TTkColor.RST)  # pyright:ignore
            NetworkScreen.labelArray[NetworkScreen.position].setColor(
                ttk.TTkColor.fg("#f1162d")  # pyright:ignore
            )

    def getScreen(self):
        widgetArray: list[TTkWidget] = [
            NetworkScreen.logoLabel,
            NetworkScreen.onlineLabel,
            NetworkScreen.offlineLabel,
        ]
        if self.savedgameexsits:
            widgetArray.append(NetworkScreen.continueLabel)
        widgetArray.append(NetworkScreen.quitLabel)
        return NetworkScreen.vboxlayout, widgetArray, self.keyCallBack
