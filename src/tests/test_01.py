import pytest
from utils import read_test_input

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
