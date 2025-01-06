# pyright:basic
# pyright:reportArgumentType=false
from typing import Any
from TermTk.TTkCore.ttk import TTkKeyEvent, TTkMouseEvent
from terminalmind.UI.abstractscreen import AbstractScreen
import TermTk as ttk
from TermTk import TTkLabel, TTkVBoxLayout
from TermTk import TTkK
from terminalmind.UI.uimanager import UIManager


class NameScreen(AbstractScreen):
    vboxlayout = TTkVBoxLayout()

    enterAscii = """
    ╔═╗╔╗╔╔╦╗╔═╗╦═╗  ╦ ╦╔═╗╦ ╦╦═╗  ╔╗╔╔═╗╔╦╗╔═╗
    ║╣ ║║║ ║ ║╣ ╠╦╝  ╚╦╝║ ║║ ║╠╦╝  ║║║╠═╣║║║║╣ 
    ╚═╝╝╚╝ ╩ ╚═╝╩╚═   ╩ ╚═╝╚═╝╩╚═  ╝╚╝╩ ╩╩ ╩╚═╝
    """

    LogoAscii: str = """
  ████████╗███████╗██████╗ ███╗   ███╗██╗███╗   ██╗ █████╗ ██╗     ███╗   ███╗██╗███╗   ██╗██████╗ 
  ╚══██╔══╝██╔════╝██╔══██╗████╗ ████║██║████╗  ██║██╔══██╗██║     ████╗ ████║██║████╗  ██║██╔══██╗
     ██║   █████╗  ██████╔╝██╔████╔██║██║██╔██╗ ██║███████║██║     ██╔████╔██║██║██╔██╗ ██║██║  ██║
     ██║   ██╔══╝  ██╔══██╗██║╚██╔╝██║██║██║╚██╗██║██╔══██║██║     ██║╚██╔╝██║██║██║╚██╗██║██║  ██║
     ██║   ███████╗██║  ██║██║ ╚═╝ ██║██║██║ ╚████║██║  ██║███████╗██║ ╚═╝ ██║██║██║ ╚████║██████╔╝
     ╚═╝   ╚══════╝╚═╝  ╚═╝╚═╝     ╚═╝╚═╝╚═╝  ╚═══╝╚═╝  ╚═╝╚══════╝╚═╝     ╚═╝╚═╝╚═╝  ╚═══╝╚═════╝ 

  """

    enterLabel = TTkLabel(text=enterAscii)  # 1
    enterLabel.setAlignment(TTkK.CENTER_ALIGN)
    # continueLabel.setColor(ttk.TTkColor.fg("#f1162d"))
    nameLabel = TTkLabel()  # 0
    nameLabel.setAlignment(TTkK.CENTER_ALIGN)
    logoLabel: TTkLabel = TTkLabel(text=LogoAscii)
    logoLabel.setAlignment(TTkK.CENTER_ALIGN)

    # vboxlayout.addWidget(continueLabel)
    # vboxlayout.addWidget(newLabel)

    def __init__(self, UIManager: UIManager):
        self.UIManager = UIManager

    @staticmethod
    def logging(text: Any):
        with open("logNameScreen.txt", "a", encoding="utf-8") as file:
            file.write(text.__str__())
            file.write("\n")

    def keyCallBack(self, kevt: TTkKeyEvent, mevt: TTkMouseEvent):
        if kevt is not None:
            if kevt.type == ttk.TTkK.Character:
                if kevt.key == "k":
                    self.UIManager.quit()

    def getScreen(self):
        widgetArray = [
            NameScreen.logoLabel,
            NameScreen.enterLabel,
            NameScreen.nameLabel,
        ]
        return NameScreen.vboxlayout, widgetArray, self.keyCallBack
