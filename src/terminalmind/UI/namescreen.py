# pyright:basic
# pyright:reportArgumentType=false
from typing import Any
from TermTk.TTkCore.ttk import TTkKeyEvent
from terminalmind.UI.abstractscreen import AbstractScreen
import TermTk as ttk
from TermTk import TTkLabel, TTkVBoxLayout, TTkWidget
from TermTk import TTkK
import terminalmind.UI.l10n as l10n
from terminalmind.UI.abstractmanager import AbstractManager


class NameScreen(AbstractScreen):
    vboxlayout = TTkVBoxLayout()

    enterAscii = l10n._("""
    ╔═╗╔╗╔╔╦╗╔═╗╦═╗  ╦ ╦╔═╗╦ ╦╦═╗  ╔╗╔╔═╗╔╦╗╔═╗
    ║╣ ║║║ ║ ║╣ ╠╦╝  ╚╦╝║ ║║ ║╠╦╝  ║║║╠═╣║║║║╣ 
    ╚═╝╝╚╝ ╩ ╚═╝╩╚═   ╩ ╚═╝╚═╝╩╚═  ╝╚╝╩ ╩╩ ╩╚═╝
    """)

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

    def __init__(self, UIManager: AbstractManager):
        self.UIManager = UIManager

    @staticmethod
    def logging(text: Any):
        with open("logNameScreen.txt", "a", encoding="utf-8") as file:
            file.write(text.__str__())
            file.write("\n")

    def keyCallBack(self, kevt: TTkKeyEvent):
        if kevt is not None:
            if kevt.type == ttk.TTkK.Character:
                if kevt.key == "k":
                    self.UIManager.quit()
                else:
                    namettkStr = NameScreen.nameLabel.text()
                    nameStr = namettkStr.__str__()
                    nameStr = nameStr.strip()
                    if nameStr.__len__() >= 10:
                        return
                    # diamfont for numbers
                    NameScreen.logging(nameStr)
                    NameScreen.nameLabel.setText(nameStr + kevt.key)
            if kevt.key == TTkK.Key_Backspace:
                nameStr = NameScreen.nameLabel.text().__str__()
                NameScreen.nameLabel.setText(nameStr[:-1])
            if kevt.key == TTkK.Key_Enter:
                nameStr = NameScreen.nameLabel.text().__str__()
                if nameStr.__len__() < 1:
                    return
                # another call to where the name needs to be set
                self.UIManager.gotontinput(nameStr)

    def getScreen(self):
        widgetArray: list[TTkWidget] = [
            NameScreen.logoLabel,
            NameScreen.enterLabel,
            NameScreen.nameLabel,
        ]
        return NameScreen.vboxlayout, widgetArray, self.keyCallBack
