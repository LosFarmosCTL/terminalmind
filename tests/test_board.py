import pytest

from terminalmind.board.board import Board, Feedback
from terminalmind.board.pin import Pin


def test_init():
    board = Board(5, 8)

    assert board.noOfRows == 5
    assert board.noOfColumns == 8

    assert board.rows == []


def test_addRow():
    board = Board(5, 2)
    board.addRow([Pin.RED, Pin.GREEN])


def test_addRow_noFeedback():
    board = Board(5, 2)

    board.addRow([Pin.RED, Pin.GREEN])

    with pytest.raises(Exception) as e:
        board.addRow([Pin.RED, Pin.GREEN])

    assert str(e.value) == "row can only be added after feedback"


def test_addRow_lessPins():
    board = Board(5, 2)

    with pytest.raises(Exception) as e:
        board.addRow([Pin.RED])

    assert str(e.value) == "incorrect number of pins in row"


def test_addRow_morePins():
    board = Board(5, 2)

    with pytest.raises(Exception) as e:
        board.addRow([Pin.RED, Pin.GREEN, Pin.BLUE])

    assert str(e.value) == "incorrect number of pins in row"


def test_addRow_maxRows():
    board = Board(2, 2)

    board.addRow([Pin.RED, Pin.GREEN])
    board.addFeedback([Pin.WHITE, Pin.BLACK])
    board.addRow([Pin.RED, Pin.GREEN])
    board.addFeedback([Pin.WHITE, Pin.BLACK])

    with pytest.raises(Exception) as e:
        board.addRow([Pin.RED, Pin.GREEN])

    assert str(e.value) == "maximum number of rows reached"


def test_addFeedback():
    board = Board(5, 2)

    board.addRow([Pin.RED, Pin.GREEN])
    board.addFeedback([Pin.WHITE, Pin.BLACK])

    assert board.feedbacks == [Feedback([Pin.WHITE, Pin.BLACK])]


def test_addFeedback_noRow():
    board = Board(5, 2)

    with pytest.raises(Exception) as e:
        board.addFeedback([Pin.WHITE, Pin.BLACK])

    assert str(e.value) == "feedback can only be added after a row"


def test_addFeedback_lessPins():
    board = Board(5, 2)

    board.addRow([Pin.RED, Pin.GREEN])

    with pytest.raises(Exception) as e:
        board.addFeedback([Pin.WHITE])

    assert str(e.value) == "incorrect number of pins in feedback"


def test_addFeedback_morePins():
    board = Board(5, 2)

    board.addRow([Pin.RED, Pin.GREEN])

    with pytest.raises(Exception) as e:
        board.addFeedback([Pin.WHITE, Pin.BLACK, Pin.BLUE])

    assert str(e.value) == "incorrect number of pins in feedback"


def test_addFeedback_maxFeedbacks():
    board = Board(2, 2)

    board.addRow([Pin.RED, Pin.GREEN])
    board.addFeedback([Pin.WHITE, Pin.BLACK])
    board.addRow([Pin.RED, Pin.GREEN])
    board.addFeedback([Pin.WHITE, Pin.BLACK])

    with pytest.raises(Exception) as e:
        board.addFeedback([Pin.WHITE, Pin.BLACK])

    assert str(e.value) == "maximum number of feedbacks reached"
