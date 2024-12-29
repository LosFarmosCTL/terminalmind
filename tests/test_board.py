from terminalmind.board.board import Board
from terminalmind.board.pin import Pin


def test_init():
    board = Board(5, 8)
    assert board.noOfRows == 5
    assert board.noOfColumns == 8

    assert board.rows == []


def test_addRow():
    board = Board(5, 2)
    board.addRow([Pin.RED, Pin.GREEN])


def test_addRow_lessPins():
    board = Board(5, 2)

    try:
        board.addRow([Pin.RED])
        assert False
    except Exception as e:
        assert str(e) == "incorrect number of pins in row"


def test_addRow_morePins():
    board = Board(5, 2)

    try:
        board.addRow([Pin.RED, Pin.GREEN, Pin.BLUE])
        assert False
    except Exception as e:
        assert str(e) == "incorrect number of pins in row"


def test_addRow_maxRows():
    board = Board(2, 2)
    board.addRow([Pin.RED, Pin.GREEN])
    board.addRow([Pin.RED, Pin.GREEN])

    try:
        board.addRow([Pin.RED, Pin.GREEN])
        assert False
    except Exception as e:
        assert str(e) == "maximum number of rows reached"
