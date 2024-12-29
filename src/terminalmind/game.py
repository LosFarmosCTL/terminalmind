from typing import final
from terminalmind.board.board import Board


@final
class Game:
    def __init__(self, rows: int, cols: int) -> None:
        self.board = Board(rows, cols)

    # TODO: initializer that creates a new game from saved state and a way to return a serializable game state for saving
