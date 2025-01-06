from dataclasses import asdict, dataclass
import json
from typing import Any
from enum import Enum
from terminalmind.board.pin import Pin
from terminalmind.board.board import Board


class Player(str, Enum):
    HUMAN = "human"
    CPU = "cpu"
    REMOTE = "remote"


@dataclass
class GameData:
    code: list[Pin]
    board: Board

    maker: Player
    breaker: Player

    gameid: int | None
    gamerid: str | None
    ip: str | None
    port: int | None


class GameSaveHandler:
    def save_game(self, data: GameData) -> None:
        try:
            with open("saved_game.json", "w") as outfile:
                json.dump(asdict(data), outfile)
        except Exception as e:
            raise Exception(f"save failed: {e}")

    def load_game(self) -> GameData:
        try:
            with open("saved_game.json", "r") as openfile:
                data: dict[str, Any] = json.load(openfile)  # pyright:ignore[reportExplicitAny]
            return GameData(**data)  # pyright:ignore[reportAny]
        except FileNotFoundError:
            raise Exception("save file not found")
        except Exception as e:
            raise Exception(f"load failed: {e}")
