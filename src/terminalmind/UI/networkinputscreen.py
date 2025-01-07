# pyright:basic
# pyright:reportArgumentType=false
from typing import Any
from TermTk.TTkCore.ttk import TTkKeyEvent
from terminalmind.UI.abstractmanager import AbstractManager
from terminalmind.UI.abstractscreen import AbstractScreen
import TermTk as ttk
from TermTk import TTkLabel, TTkVBoxLayout, TTkWidget
from TermTk import TTkK
import re
import terminalmind.UI.l10n as l10n


class NetworkInputScreen(AbstractScreen):
    vboxlayout = TTkVBoxLayout()

    enterIPAscii = l10n._("""
    ╔═╗╔╗╔╔╦╗╔═╗╦═╗  ╦╔═╗
    ║╣ ║║║ ║ ║╣ ╠╦╝  ║╠═╝
    ╚═╝╝╚╝ ╩ ╚═╝╩╚═  ╩╩  
    """)

    enterPortAscii = l10n._("""
    ╔═╗╔╗╔╔╦╗╔═╗╦═╗  ╔═╗╔═╗╦═╗╔╦╗
    ║╣ ║║║ ║ ║╣ ╠╦╝  ╠═╝║ ║╠╦╝ ║ 
    ╚═╝╝╚╝ ╩ ╚═╝╩╚═  ╩  ╚═╝╩╚═ ╩ 
    """)

    conitnueAscii = l10n._("""
    ╔═╗╔═╗╔╗╔╔╦╗╦╔╗╔╦ ╦╔═╗
    ║  ║ ║║║║ ║ ║║║║║ ║║╣ 
    ╚═╝╚═╝╝╚╝ ╩ ╩╝╚╝╚═╝╚═╝
    """)

    LogoAscii: str = """
  ████████╗███████╗██████╗ ███╗   ███╗██╗███╗   ██╗ █████╗ ██╗     ███╗   ███╗██╗███╗   ██╗██████╗ 
  ╚══██╔══╝██╔════╝██╔══██╗████╗ ████║██║████╗  ██║██╔══██╗██║     ████╗ ████║██║████╗  ██║██╔══██╗
     ██║   █████╗  ██████╔╝██╔████╔██║██║██╔██╗ ██║███████║██║     ██╔████╔██║██║██╔██╗ ██║██║  ██║
     ██║   ██╔══╝  ██╔══██╗██║╚██╔╝██║██║██║╚██╗██║██╔══██║██║     ██║╚██╔╝██║██║██║╚██╗██║██║  ██║
     ██║   ███████╗██║  ██║██║ ╚═╝ ██║██║██║ ╚████║██║  ██║███████╗██║ ╚═╝ ██║██║██║ ╚████║██████╔╝
     ╚═╝   ╚══════╝╚═╝  ╚═╝╚═╝     ╚═╝╚═╝╚═╝  ╚═══╝╚═╝  ╚═╝╚══════╝╚═╝     ╚═╝╚═╝╚═╝  ╚═══╝╚═════╝ 

  """

    enterIPLabel = TTkLabel(text=enterIPAscii)
    enterIPLabel.setAlignment(TTkK.CENTER_ALIGN)
    # continueLabel.setColor(ttk.TTkColor.fg("#f1162d"))
    IPLabel = TTkLabel()  # 0
    IPLabel.setAlignment(TTkK.CENTER_ALIGN)
    logoLabel: TTkLabel = TTkLabel(text=LogoAscii)
    logoLabel.setAlignment(TTkK.CENTER_ALIGN)
    enterPortLabel = TTkLabel(text=enterPortAscii)
    enterPortLabel.setAlignment(TTkK.CENTER_ALIGN)
    PortLabel = TTkLabel()
    PortLabel.setAlignment(TTkK.CENTER_ALIGN)
    continueLabel = TTkLabel(text=conitnueAscii)
    continueLabel.setAlignment(TTkK.CENTER_ALIGN)

    notIncludedLabel = TTkLabel(text="Not Included")

    activeLabelArray = [IPLabel, PortLabel, notIncludedLabel]
    showLabel = [enterIPLabel, enterPortLabel, continueLabel]
    # activeLabel = IPLabel

    # vboxlayout.addWidget(continueLabel)
    # vboxlayout.addWidget(newLabel)

    def __init__(self, UIManager: AbstractManager):
        self.UIManager = UIManager
        self.activeLabel = NetworkInputScreen.IPLabel
        self.enterIPLabel.setColor(ttk.TTkColor.fg("#f1162d"))
        self.selectedItem = 0

    @staticmethod
    def logging(text: Any):
        with open("logNetworkInputScreen.txt", "a", encoding="utf-8") as file:
            file.write(text.__str__())
            file.write("\n")

    def keyCallBack(self, kevt: TTkKeyEvent):
        if kevt is not None:
            # NetworkInputScreen.logging(f"{kevt.key}")
            if kevt.key == "k":
                self.UIManager.quit()
            elif kevt.key in [
                "0",
                "1",
                "2",
                "3",
                "4",
                "5",
                "6",
                "7",
                "8",
                "9",
                ".",
            ]:
                ipttkStr = self.activeLabel.text()
                ipStr = ipttkStr.__str__()
                ipStr = ipStr.strip()
                if self.activeLabel == self.IPLabel:
                    if ipStr.__len__() >= 15:
                        return
                if self.activeLabel == self.PortLabel:
                    if ipStr.__len__() >= 5:
                        return
                ipStr += kevt.key
                NetworkInputScreen.logging("setting text")
                self.activeLabel.setText(ipStr)
                # diamfont for numbers
            match kevt.key:
                case TTkK.Key_Backspace:
                    ipStr = self.activeLabel.text().__str__()
                    self.activeLabel.setText(ipStr[:-1])
                case TTkK.Key_Enter:
                    if self.selectedItem == 2:
                        ipStr = self.IPLabel.text().__str__()
                        portStr = self.PortLabel.text().__str__()
                        if self.is_valid_ip(ipStr) and int(portStr) < 65536 and int(portStr) > 0:
                            NetworkInputScreen.logging(f"input accepted {ipStr}:{portStr}")
                            self.UIManager.gotocpuorhuman(ipStr, int(portStr))
                case TTkK.Key_Down:
                    if self.selectedItem < 2:
                        self.selectedItem += 1
                case TTkK.Key_Up:
                    if self.selectedItem > 0:
                        self.selectedItem -= 1

            for label in NetworkInputScreen.showLabel:
                label.setColor(ttk.TTkColor.RST)
            NetworkInputScreen.showLabel[self.selectedItem].setColor(ttk.TTkColor.fg("#f1162d"))
            self.activeLabel = NetworkInputScreen.activeLabelArray[self.selectedItem]
            # NetworkInputScreen.logging(f"selected item {self.selectedItem}")

    def getScreen(self):
        widgetArray: list[TTkWidget] = [
            # self.logoLabel,
            self.enterIPLabel,
            self.IPLabel,
            self.enterPortLabel,
            self.PortLabel,
            self.continueLabel,
        ]
        return NetworkInputScreen.vboxlayout, widgetArray, self.keyCallBack

    def is_valid_ip(self, ip: str):
        pattern = r"^((25[0-5]|2[0-4][0-9]|[0-1]?[0-9][0-9]?)\.){3}(25[0-5]|2[0-4][0-9]|[0-1]?[0-9][0-9]?)$"
        return re.match(pattern, ip) is not None
