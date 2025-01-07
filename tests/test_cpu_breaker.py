from terminalmind.board.pin import Pin
from terminalmind.codebreaker.cpubreaker import CPUCodeBreaker
from terminalmind.board.board import Board


def test_init():
    cpu_breaker = CPUCodeBreaker(5, 8)

    assert cpu_breaker.positions == 5
    assert cpu_breaker.colors == 8
    assert len(cpu_breaker.possible_codes) == 8**5
    assert len(cpu_breaker.initial_guess) == 5
    assert cpu_breaker.initial_guess == [Pin.RED, Pin.RED, Pin.GREEN, Pin.GREEN, Pin.YELLOW]

    # assert that every possible code is unique
    assert len(set(map(tuple, cpu_breaker.possible_codes))) == len(cpu_breaker.possible_codes)


def test_init_with_board():
    board = Board(10, 5)
    board.add_row([Pin.RED, Pin.RED, Pin.GREEN, Pin.GREEN, Pin.YELLOW])
    board.add_feedback([Pin.BLACK, Pin.WHITE, Pin.WHITE])

    cpu_breaker = CPUCodeBreaker(5, 8, board)

    assert cpu_breaker.possible_codes[0] == [Pin.RED, Pin.GREEN, Pin.RED, Pin.BLUE, Pin.BLUE]


def test_get_guess_initial():
    board = Board(10, 5)
    cpu_breaker = CPUCodeBreaker(5, 8, board)

    guess = cpu_breaker.get_guess(board)

    assert guess.pins == [Pin.RED, Pin.RED, Pin.GREEN, Pin.GREEN, Pin.YELLOW]


def test_get_guess():
    board = Board(10, 5)
    board.add_row([Pin.RED, Pin.RED, Pin.GREEN, Pin.GREEN, Pin.YELLOW])
    board.add_feedback([Pin.BLACK, Pin.WHITE, Pin.WHITE])

    cpu_breaker = CPUCodeBreaker(5, 8, board)

    guess = cpu_breaker.get_guess(board)

    assert guess.pins == [Pin.RED, Pin.GREEN, Pin.RED, Pin.BLUE, Pin.BLUE]
