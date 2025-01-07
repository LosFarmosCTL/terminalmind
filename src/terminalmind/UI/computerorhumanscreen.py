# pyright:basic
from typing import Any
from TermTk.TTkCore.ttk import TTkKeyEvent
from terminalmind.UI.abstractmanager import AbstractManager
from terminalmind.UI.abstractscreen import AbstractScreen
import TermTk as ttk
from TermTk import TTkLabel, TTkVBoxLayout, TTkWidget
from TermTk import TTkK
import terminalmind.UI.l10n as l10n


class ComputerOrHumanScreen(AbstractScreen):
    vboxlayout = TTkVBoxLayout()

    playYourselfAscii = l10n._("""
    ╔═╗╦  ╔═╗╦ ╦  ╦ ╦╔═╗╦ ╦╦═╗╔═╗╔═╗╦  ╔═╗
    ╠═╝║  ╠═╣╚╦╝  ╚╦╝║ ║║ ║╠╦╝╚═╗║╣ ║  ╠╣ 
    ╩  ╩═╝╩ ╩ ╩    ╩ ╚═╝╚═╝╩╚═╚═╝╚═╝╩═╝╚  
    """)

    letCPUPlayAscii = l10n._("""
    ╦  ╔═╗╔╦╗  ╔═╗╔═╗╦ ╦  ╔═╗╦  ╔═╗╦ ╦    
    ║  ║╣  ║   ║  ╠═╝║ ║  ╠═╝║  ╠═╣╚╦╝    
    ╩═╝╚═╝ ╩   ╚═╝╩  ╚═╝  ╩  ╩═╝╩ ╩ ╩     
    """)

    LogoAscii: str = """
  ████████╗███████╗██████╗ ███╗   ███╗██╗███╗   ██╗ █████╗ ██╗     ███╗   ███╗██╗███╗   ██╗██████╗ 
  ╚══██╔══╝██╔════╝██╔══██╗████╗ ████║██║████╗  ██║██╔══██╗██║     ████╗ ████║██║████╗  ██║██╔══██╗
     ██║   █████╗  ██████╔╝██╔████╔██║██║██╔██╗ ██║███████║██║     ██╔████╔██║██║██╔██╗ ██║██║  ██║
     ██║   ██╔══╝  ██╔══██╗██║╚██╔╝██║██║██║╚██╗██║██╔══██║██║     ██║╚██╔╝██║██║██║╚██╗██║██║  ██║
     ██║   ███████╗██║  ██║██║ ╚═╝ ██║██║██║ ╚████║██║  ██║███████╗██║ ╚═╝ ██║██║██║ ╚████║██████╔╝
     ╚═╝   ╚══════╝╚═╝  ╚═╝╚═╝     ╚═╝╚═╝╚═╝  ╚═══╝╚═╝  ╚═╝╚══════╝╚═╝     ╚═╝╚═╝╚═╝  ╚═══╝╚═════╝ 

  """

    playYourselfLabel = TTkLabel(text=playYourselfAscii)  # 1 #pyright:ignore
    playYourselfLabel.setColor(ttk.TTkColor.fg("#f1162d"))  # pyright:ignore
    letCpuPlayLabel = TTkLabel(text=letCPUPlayAscii)  # 0 #pyright:ignore
    logoLabel: TTkLabel = TTkLabel(text=LogoAscii)  # pyright:ignore

    # vboxlayout.addWidget(continueLabel)
    # vboxlayout.addWidget(newLabel)

    labelArray = [playYourselfLabel, letCpuPlayLabel]
    selectedItem = 0

    def __init__(self, UIManager: AbstractManager):
        self.UIManager = UIManager

    @staticmethod
    def logging(text: Any):
        with open("logComputerOrHumanScreen.txt", "a") as file:
            file.write(text.__str__())
            file.write("\n")

    def keyCallBack(self, kevt: TTkKeyEvent):
        if kevt is not None:
            if kevt.type == ttk.TTkK.Character:
                if kevt.key == "k":
                    self.UIManager.quit()

            match kevt.key:
                case TTkK.Key_Down:
                    ComputerOrHumanScreen.logging("down")
                    if ComputerOrHumanScreen.selectedItem == 0:
                        ComputerOrHumanScreen.logging("down check passed")
                        ComputerOrHumanScreen.labelArray[ComputerOrHumanScreen.selectedItem].setColor(ttk.TTkColor.RST)  # pyright:ignore
                        ComputerOrHumanScreen.selectedItem = 1
                        ComputerOrHumanScreen.labelArray[ComputerOrHumanScreen.selectedItem].setColor(
                            ttk.TTkColor.fg("#f1162d")  # pyright:ignore
                        )
                case TTkK.Key_Up:
                    if ComputerOrHumanScreen.selectedItem == 1:
                        ComputerOrHumanScreen.labelArray[ComputerOrHumanScreen.selectedItem].setColor(ttk.TTkColor.RST)  # pyright:ignore
                        ComputerOrHumanScreen.selectedItem = 0
                        ComputerOrHumanScreen.labelArray[ComputerOrHumanScreen.selectedItem].setColor(
                            ttk.TTkColor.fg("#f1162d")  # pyright:ignore
                        )
                case TTkK.Key_Enter:
                    if ComputerOrHumanScreen.selectedItem == 0:
                        self.UIManager.gotochooseamountonline(player="human")
                    elif ComputerOrHumanScreen.selectedItem == 1:
                        self.UIManager.gotochooseamountonline(player="cpu")

    def getScreen(self):
        widgetArray: list[TTkWidget] = [
            ComputerOrHumanScreen.logoLabel,
            ComputerOrHumanScreen.playYourselfLabel,
            ComputerOrHumanScreen.letCpuPlayLabel,
        ]
        return ComputerOrHumanScreen.vboxlayout, widgetArray, self.keyCallBack
