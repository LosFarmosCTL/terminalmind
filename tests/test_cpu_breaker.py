from terminalmind.board.pin import Pin
from terminalmind.codebreaker.cpubreaker import CPUCodeBreaker


def test_init():
    cpu_breaker = CPUCodeBreaker(5, 8)

    assert cpu_breaker.positions == 5
    assert cpu_breaker.colors == 8
    assert len(cpu_breaker.possible_codes) == 8**5
    assert len(cpu_breaker.initial_guess) == 5
    assert cpu_breaker.initial_guess == [Pin.RED, Pin.RED, Pin.GREEN, Pin.GREEN, Pin.YELLOW]

    # assert that every possible code is unique
    assert len(set(map(tuple, cpu_breaker.possible_codes))) == len(cpu_breaker.possible_codes)
