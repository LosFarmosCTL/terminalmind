# pyright:basic
# pyright:reportArgumentType=false
from typing import Any
from TermTk.TTkCore.ttk import TTkKeyEvent, TTkMouseEvent
from abstractscreen import AbstractScreen
import TermTk as ttk
from TermTk import TTkLabel, TTkVBoxLayout
from TermTk import TTkK


class NetworkInputScreen(AbstractScreen):
    vboxlayout = TTkVBoxLayout()

    enterIPAscii = """
    ╔═╗╔╗╔╔╦╗╔═╗╦═╗  ╦╔═╗
    ║╣ ║║║ ║ ║╣ ╠╦╝  ║╠═╝
    ╚═╝╝╚╝ ╩ ╚═╝╩╚═  ╩╩  
    """

    etnerPortAscii = """
    ╔═╗╔╗╔╔╦╗╔═╗╦═╗  ╔═╗╔═╗╦═╗╔╦╗
    ║╣ ║║║ ║ ║╣ ╠╦╝  ╠═╝║ ║╠╦╝ ║ 
    ╚═╝╝╚╝ ╩ ╚═╝╩╚═  ╩  ╚═╝╩╚═ ╩ 
    """

    LogoAscii: str = """
  ████████╗███████╗██████╗ ███╗   ███╗██╗███╗   ██╗ █████╗ ██╗     ███╗   ███╗██╗███╗   ██╗██████╗ 
  ╚══██╔══╝██╔════╝██╔══██╗████╗ ████║██║████╗  ██║██╔══██╗██║     ████╗ ████║██║████╗  ██║██╔══██╗
     ██║   █████╗  ██████╔╝██╔████╔██║██║██╔██╗ ██║███████║██║     ██╔████╔██║██║██╔██╗ ██║██║  ██║
     ██║   ██╔══╝  ██╔══██╗██║╚██╔╝██║██║██║╚██╗██║██╔══██║██║     ██║╚██╔╝██║██║██║╚██╗██║██║  ██║
     ██║   ███████╗██║  ██║██║ ╚═╝ ██║██║██║ ╚████║██║  ██║███████╗██║ ╚═╝ ██║██║██║ ╚████║██████╔╝
     ╚═╝   ╚══════╝╚═╝  ╚═╝╚═╝     ╚═╝╚═╝╚═╝  ╚═══╝╚═╝  ╚═╝╚══════╝╚═╝     ╚═╝╚═╝╚═╝  ╚═══╝╚═════╝ 

  """

    enterLabel = TTkLabel(text=enterIPAscii)
    enterLabel.setAlignment(TTkK.CENTER_ALIGN)
    # continueLabel.setColor(ttk.TTkColor.fg("#f1162d"))
    nameLabel = TTkLabel()  # 0
    nameLabel.setAlignment(TTkK.CENTER_ALIGN)
    logoLabel: TTkLabel = TTkLabel(text=LogoAscii)
    logoLabel.setAlignment(TTkK.CENTER_ALIGN)

    # vboxlayout.addWidget(continueLabel)
    # vboxlayout.addWidget(newLabel)

    def __init__(self, UIManager):
        self.UIManager = UIManager

    @staticmethod
    def logging(text: Any):
        with open("logNetworkInputScreen.txt", "a", encoding="utf-8") as file:
            file.write(text.__str__())
            file.write("\n")

    def keyCallBack(self, kevt: TTkKeyEvent, mevt: TTkMouseEvent):
        if kevt is not None:
            if kevt.type == ttk.TTkK.Character:
                if kevt.key == "k":
                    self.UIManager.quit()

    def getScreen(self):
        widgetArray = [
            NetworkInputScreen.logoLabel,
            NetworkInputScreen.enterLabel,
            NetworkInputScreen.nameLabel,
        ]
        return NetworkInputScreen.vboxlayout, widgetArray, self.keyCallBack
