from terminalmind.UI.l10n import Translator, _
# from .terminalmind import TerminalMind


def main():
    translator = Translator()
    translator.set_language("de")
    print(_("help"))
    translator.set_language("en")
    print(_("help"))
    translator.set_language("fr")


if __name__ == "__main__":  # pragma: no cover
    main()
