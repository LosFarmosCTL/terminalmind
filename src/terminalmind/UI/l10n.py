import gettext
import os

_ = lambda text: text


class Translator:
    def __init__(self):
        self.setup_translation("en")

    def setup_translation(self, language: str) -> None:
        global _
        if language != "en":
            try:
                lang = gettext.translation(
                    "text", localedir=print(os.path.join(os.path.dirname(__file__), "locales")), languages=[language]
                )
                lang.install()

                _ = lang.gettext

            except FileNotFoundError:
                print(f"Translation file for '{language}' not found")
        else:
            _ = lambda text: text

    def set_language(self, language: str):
        self.setup_translation(language)


# testing
if __name__ == "__main__":
    translator = Translator()
    translator.set_language("de")
    print(_("help"))
    translator.set_language("en")
    print(_("help"))

    print(os.path.join(os.path.dirname(__file__), "locales"))

    if os.path.exists("locales/de/LC_MESSAGES/text.mo"):
        print("SUCCESS")
    else:
        print("HS")
