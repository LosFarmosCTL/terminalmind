from .terminalmind import TerminalMind


def main():
    """Entrypoint for the application."""
    game = TerminalMind()
    game.run()


if __name__ == "__main__":  # pragma: no cover
    main()
