# pyright:standard
from typing import Any, Callable, List

from TermTk.TTkCore.ttk import TTkKeyEvent
from TermTk.TTkWidgets import TTkWidget
from TermTk import TTkLayout, TTkString, TTkVBoxLayout
import TermTk as ttk
from TermTk import TTkK
from TermTk import TTkLabel
from terminalmind.UI.abstractmanager import AbstractManager
from terminalmind.UI.abstractscreen import AbstractScreen
import terminalmind.UI.l10n as l10n


class TitleScreen(AbstractScreen):
    # looks fucked, but isnt
    MakerAscii: str = l10n._("""
  ╔═╗┬  ┌─┐┬ ┬  ┌─┐┌─┐  ╔╦╗┌─┐┬┌─┌─┐┬─┐
  ╠═╝│  ├─┤└┬┘  ├─┤└─┐  ║║║├─┤├┴┐├┤ ├┬┘
  ╩  ┴─┘┴ ┴ ┴   ┴ ┴└─┘  ╩ ╩┴ ┴┴ ┴└─┘┴└─
  """)

    BreakerAscii: str = l10n._("""
  ╔═╗┬  ┌─┐┬ ┬  ┌─┐┌─┐  ╔╗ ┬─┐┌─┐┌─┐┬┌─┌─┐┬─┐
  ╠═╝│  ├─┤└┬┘  ├─┤└─┐  ╠╩╗├┬┘├┤ ├─┤├┴┐├┤ ├┬┘
  ╩  ┴─┘┴ ┴ ┴   ┴ ┴└─┘  ╚═╝┴└─└─┘┴ ┴┴ ┴└─┘┴└─
  """)

    QuitAscii: str = l10n._("""
  ╔═╗ ┬ ┬┬┌┬┐
  ║═╬╗│ ││ │ 
  ╚═╝╚└─┘┴ ┴  
  """)

    manager: AbstractManager

    LogoAscii: str = """
  ████████╗███████╗██████╗ ███╗   ███╗██╗███╗   ██╗ █████╗ ██╗     ███╗   ███╗██╗███╗   ██╗██████╗ 
  ╚══██╔══╝██╔════╝██╔══██╗████╗ ████║██║████╗  ██║██╔══██╗██║     ████╗ ████║██║████╗  ██║██╔══██╗
     ██║   █████╗  ██████╔╝██╔████╔██║██║██╔██╗ ██║███████║██║     ██╔████╔██║██║██╔██╗ ██║██║  ██║
     ██║   ██╔══╝  ██╔══██╗██║╚██╔╝██║██║██║╚██╗██║██╔══██║██║     ██║╚██╔╝██║██║██║╚██╗██║██║  ██║
     ██║   ███████╗██║  ██║██║ ╚═╝ ██║██║██║ ╚████║██║  ██║███████╗██║ ╚═╝ ██║██║██║ ╚████║██████╔╝
     ╚═╝   ╚══════╝╚═╝  ╚═╝╚═╝     ╚═╝╚═╝╚═╝  ╚═══╝╚═╝  ╚═╝╚══════╝╚═╝     ╚═╝╚═╝╚═╝  ╚═══╝╚═════╝ 

  """

    makerTTkString: TTkString = TTkString(text=MakerAscii)
    quitTTkString: TTkString = TTkString(text=QuitAscii)
    breakerTTkString: TTkString = TTkString(text=BreakerAscii)
    logoTTkString: TTkString = TTkString(
        text=LogoAscii,
        color=ttk.TTkColor.fg("#FFFFFF"),  # pyright:ignore
    )

    makerLabel: TTkLabel = TTkLabel(
        text=makerTTkString,
        color=ttk.TTkColor.fg("#f1162d"),  # pyright:ignore
    )
    breakerLabel: TTkLabel = TTkLabel(text=breakerTTkString)
    quitLabel: TTkLabel = TTkLabel(text=quitTTkString)
    logoLabel: TTkLabel = TTkLabel(text=logoTTkString)

    itemValue = 0  # value from 0-2

    labelArray = [makerLabel, breakerLabel, quitLabel]

    def __init__(self, manager: AbstractManager):
        self.manager = manager

    @staticmethod
    def logging(text: Any):
        with open("logTitleScreen.log", "a") as file:
            file.write(text.__str__())
            file.write("\n")

    def keyCallBack(self, kevt: TTkKeyEvent):
        if kevt is not None:
            if kevt.type == TTkK.Character:
                if kevt.key == "k":
                    # logging("passed key check")
                    return

            # logging(kevt.key)
            match kevt.key:
                case TTkK.Key_Up:  # up arrow
                    if TitleScreen.itemValue == 0:
                        return
                    else:
                        TitleScreen.itemValue -= 1
                        TitleScreen.logging("up")
                case TTkK.Key_Down:  # down arrow
                    if TitleScreen.itemValue == 2:
                        return
                    else:
                        TitleScreen.itemValue += 1
                        TitleScreen.logging("down")
                case TTkK.Key_Enter:  # enter
                    if TitleScreen.itemValue == 0:
                        self.manager.gotochooseamountoffline("maker")

                    elif TitleScreen.itemValue == 1:
                        self.manager.gotochooseamountoffline("breaker")

                    elif TitleScreen.itemValue == 2:
                        self.manager.quit()
            for label in TitleScreen.labelArray:
                label.setColor(ttk.TTkColor.RST)  # pyright:ignore

            TitleScreen.labelArray[TitleScreen.itemValue].setColor(ttk.TTkColor.fg("#f1162d"))  # pyright:ignore

    # reset all at the end, and then set the new one

    def getScreen(
        self,
    ) -> tuple[TTkLayout, list[TTkWidget], Callable[[TTkKeyEvent], None]]:
        widgetArray: List[TTkWidget] = [
            TitleScreen.logoLabel,
            TitleScreen.makerLabel,
            TitleScreen.breakerLabel,
            TitleScreen.quitLabel,
        ]
        return TTkVBoxLayout(), widgetArray, self.keyCallBack
