import pytest
from utils import read_test_input
from advent2025.safe import (
    Dial,
    password,
    password_0x434C49434B,
)

example = """
L68
L30
R48
L5
R60
L55
L1
L99
R14
L82
"""

@pytest.fixture
def example_input():
    return read_test_input(example)


def test_example_len(example_input):
    assert len(example_input) == 10


@pytest.mark.parametrize('dial, rotation, dial_after', [
    (11, 'R8', 19),
    (50, 'L68', 82),
    (82, 'L30', 52),
    (52, 'R48', 0),
    (0, 'L5', 95),
    (95, 'R60', 55),
    (55, 'L55', 0),
    (0, 'L1', 99),
    (99, 'L99', 0),
    (0, 'R14', 14),
    (14, 'L82', 32),
])
def test_move_dial(dial, rotation, dial_after):
    assert Dial(dial).apply(rotation) == Dial(dial_after)


def test_password(example_input):
    assert password(example_input, dial_start=50) == 3

def test_password_default_dial(example_input):
    assert password(example_input) == 3

def test_password_0x434C49434B(example_input):
    assert password_0x434C49434B(example_input) == 6
