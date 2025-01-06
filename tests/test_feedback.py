from terminalmind.board.board import Feedback
from terminalmind.board.pin import Pin


def test_init_pins():
    pins = [Pin.BLACK, Pin.WHITE]
    feedback = Feedback(pins=pins)

    assert feedback.pins == pins


def test_init_pin_string():
    pinString = "87"
    feedback = Feedback(pinString=pinString)

    assert feedback.pins == [Pin.BLACK, Pin.WHITE]
