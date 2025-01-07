# pyright:basic
# pyright:reportArgumentType=false
from typing import Any
from TermTk.TTkCore.ttk import TTkKeyEvent
from terminalmind.UI.abstractscreen import AbstractScreen
import TermTk as ttk
from TermTk import TTkLabel, TTkVBoxLayout, TTkWidget, widget
from TermTk import TTkK


class WinLose(AbstractScreen):
    vboxlayout = TTkVBoxLayout()

    winAscii = """
  ██╗   ██╗ ██████╗ ██╗   ██╗    ██╗    ██╗██╗███╗   ██╗
  ╚██╗ ██╔╝██╔═══██╗██║   ██║    ██║    ██║██║████╗  ██║
    ╚████╔╝██║   ██║██║   ██║    ██║ █╗ ██║██║██╔██╗ ██║
    ╚██╔╝  ██║   ██║██║   ██║    ██║███╗██║██║██║╚██╗██║
    ██║   ╚██████╔╝╚██████╔╝    ╚███╔███╔╝██║██║ ╚████║
    ╚═╝    ╚═════╝  ╚═════╝      ╚══╝╚══╝ ╚═╝╚═╝  ╚═══╝
                                                      
                                                                                                                                           
    """

    loseAscii = """
    ▓██   ██▓ ▒█████   █    ██     ██▓     ▒█████    ██████ ▓█████ 
    ▒██  ██▒▒██▒  ██▒ ██  ▓██▒   ▓██▒    ▒██▒  ██▒▒██    ▒ ▓█   ▀ 
    ▒██ ██░▒██░  ██▒▓██  ▒██░   ▒██░    ▒██░  ██▒░ ▓██▄   ▒███   
    ░ ▐██▓░▒██   ██░▓▓█  ░██░   ▒██░    ▒██   ██░  ▒   ██▒▒▓█  ▄ 
    ░ ██▒▓░░ ████▓▒░▒▒█████▓    ░██████▒░ ████▓▒░▒██████▒▒░▒████▒
    ██▒▒▒ ░ ▒░▒░▒░ ░▒▓▒ ▒ ▒    ░ ▒░▓  ░░ ▒░▒░▒░ ▒ ▒▓▒ ▒ ░░░ ▒░ ░
    ▓██ ░▒░   ░ ▒ ▒░ ░░▒░ ░ ░    ░ ░ ▒  ░  ░ ▒ ▒░ ░ ░▒  ░ ░ ░ ░  ░
    ▒ ▒ ░░  ░ ░ ░ ▒   ░░░ ░ ░      ░ ░   ░ ░ ░ ▒  ░  ░  ░     ░   
    ░ ░         ░ ░     ░            ░  ░    ░ ░        ░     ░  ░
    ░ ░                                                           
    """

    LogoAscii: str = """
  ████████╗███████╗██████╗ ███╗   ███╗██╗███╗   ██╗ █████╗ ██╗     ███╗   ███╗██╗███╗   ██╗██████╗ 
  ╚══██╔══╝██╔════╝██╔══██╗████╗ ████║██║████╗  ██║██╔══██╗██║     ████╗ ████║██║████╗  ██║██╔══██╗
     ██║   █████╗  ██████╔╝██╔████╔██║██║██╔██╗ ██║███████║██║     ██╔████╔██║██║██╔██╗ ██║██║  ██║
     ██║   ██╔══╝  ██╔══██╗██║╚██╔╝██║██║██║╚██╗██║██╔══██║██║     ██║╚██╔╝██║██║██║╚██╗██║██║  ██║
     ██║   ███████╗██║  ██║██║ ╚═╝ ██║██║██║ ╚████║██║  ██║███████╗██║ ╚═╝ ██║██║██║ ╚████║██████╔╝
     ╚═╝   ╚══════╝╚═╝  ╚═╝╚═╝     ╚═╝╚═╝╚═╝  ╚═══╝╚═╝  ╚═╝╚══════╝╚═╝     ╚═╝╚═╝╚═╝  ╚═══╝╚═════╝ 

  """
    emptylabel = TTkLabel(text="")

    winLabel = TTkLabel(text=winAscii)  # 1
    winLabel.setAlignment(
        TTkK.CENTER_ALIGN,
    )
    # continueLabel.setColor(ttk.TTkColor.fg("#f1162d"))
    loseLabel = TTkLabel(text=loseAscii)  # 0
    loseLabel.setAlignment(TTkK.CENTER_ALIGN)
    logoLabel: TTkLabel = TTkLabel(text=LogoAscii)
    logoLabel.setAlignment(TTkK.CENTER_ALIGN)

    # vboxlayout.addWidget(continueLabel)
    # vboxlayout.addWidget(newLabel)

    def __init__(self, UIManager, win: bool):
        self.UIManager = UIManager
        self.win = win

    @staticmethod
    def logging(text: Any):
        with open("logWinLose.txt", "a", encoding="utf-8") as file:
            file.write(text.__str__())
            file.write("\n")

    def keyCallBack(self, kevt: TTkKeyEvent):
        if kevt is not None:
            if kevt.type == ttk.TTkK.Character:
                if kevt.key == "k":
                    self.UIManager.quit()
            if kevt.key == TTkK.Key_Enter:
                pass  # go to title screen here

    def getScreen(self):
        widgetArray: list[TTkWidget] = []
        if self.win:
            widgetArray = [
                self.emptylabel,
                self.winLabel,
                self.logoLabel,
            ]
        else:
            widgetArray = [
                self.emptylabel,
                self.loseLabel,
                self.logoLabel,
            ]
        return WinLose.vboxlayout, widgetArray, self.keyCallBack
