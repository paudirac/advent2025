import pytest
from utils import read_test_input
from advent2025.safe import (
    Dial,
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
])
def test_move_dial(dial, rotation, dial_after):
    assert Dial(dial).apply(rotation) == Dial(dial_after)
