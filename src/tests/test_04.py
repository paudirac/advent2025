import pytest
from utils import read_test_input
from advent2025.printing import (
    accessible_rolls,
    Diagram,
)
import logging


log = logging.getLogger(__name__)


@pytest.fixture
def lines():
    return read_test_input("""
..@@.@@@@.
@@@.@.@.@@
@@@@@.@.@@
@.@@@@..@.
@@.@@@@.@@
.@@@@@@@.@
.@.@.@.@@@
@.@@@.@@@@
.@@@@@@@@.
@.@.@@@.@.
""")


def test_accessible_rolls(lines):
    assert accessible_rolls(lines) == 13 


def test_print_input(lines):
    diagram = Diagram.from_lines(lines)
    assert diagram.dimensions == (10, 10)
    for d,l in zip(str(diagram).split('\n'), list(lines)):
        assert d == l
