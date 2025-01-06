from terminalmind.board.board import BoardRow
from terminalmind.board.pin import Pin


def test_init():
    pins = [Pin.RED, Pin.GREEN, Pin.YELLOW, Pin.BLUE]
    row = BoardRow(pins)

    assert row.pins == pins


def test_pin_string():
    pins = [Pin.RED, Pin.GREEN, Pin.YELLOW, Pin.BLUE]
    row = BoardRow(pins)

    assert row.pinString() == "1234"
