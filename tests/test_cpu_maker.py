from terminalmind.board.board import BoardRow
from terminalmind.board.pin import Pin
from terminalmind.codemaker.cpumaker import CPUCodeMaker


def test_init():
    maker = CPUCodeMaker(5, 8)
    assert maker.positions == 5
    assert maker.colors == 8

    assert len(maker.code) == 5


def test_get_feedback_all_black():
    maker = CPUCodeMaker(5, 8)
    maker.code = [Pin(1), Pin(2), Pin(3), Pin(4), Pin(5)]

    feedback = maker.getFeedback(row=BoardRow([Pin(1), Pin(2), Pin(3), Pin(4), Pin(5)]))

    assert feedback.pins == [Pin.BLACK, Pin.BLACK, Pin.BLACK, Pin.BLACK, Pin.BLACK]


def test_get_feedback_all_white():
    maker = CPUCodeMaker(5, 8)
    maker.code = [Pin(1), Pin(2), Pin(4), Pin(4), Pin(5)]

    feedback = maker.getFeedback(row=BoardRow([Pin(4), Pin(4), Pin(2), Pin(5), Pin(1)]))

    assert feedback.pins == [Pin.WHITE, Pin.WHITE, Pin.WHITE, Pin.WHITE, Pin.WHITE]


def test_get_feedback_mixed():
    maker = CPUCodeMaker(5, 8)
    maker.code = [Pin(1), Pin(2), Pin(3), Pin(4), Pin(5)]

    feedback = maker.getFeedback(row=BoardRow([Pin(1), Pin(2), Pin(3), Pin(5), Pin(4)]))

    assert feedback.pins == [Pin.BLACK, Pin.BLACK, Pin.BLACK, Pin.WHITE, Pin.WHITE]


def test_get_feedback_partially_correct():
    maker = CPUCodeMaker(5, 8)
    maker.code = [Pin(1), Pin(2), Pin(3), Pin(4), Pin(5)]

    feedback = maker.getFeedback(row=BoardRow([Pin(1), Pin(2), Pin(3), Pin(5), Pin(6)]))

    assert feedback.pins == [Pin.BLACK, Pin.BLACK, Pin.BLACK, Pin.WHITE]


def test_get_feedback_nothing_correct():
    maker = CPUCodeMaker(5, 8)
    maker.code = [Pin(1), Pin(2), Pin(2), Pin(1), Pin(2)]

    feedback = maker.getFeedback(row=BoardRow([Pin(3), Pin(3), Pin(4), Pin(5), Pin(6)]))

    assert feedback.pins == []
