import pytest
from utils import read_test_input
from advent2025.printing import (
    accessible_rolls,
    Diagram,
    all_removable_rolls,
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

@pytest.mark.parametrize('position, value', [
    ((0,0), '.'),
    ((2,0), '@'),
    ((9,9), '.'),
])
def test_getitem(position, value, lines):
    diagram = Diagram.from_lines(lines)
    assert diagram[position] == value


# 0 1 2
# 3 + 4
# 5 6 7

@pytest.mark.parametrize('position, values', [
    ((0,0), [
                      '.',
                 '@', '@']),
    ((2,0), [
             '.',      '@',
             '@', '@', '.']),
    ((9,9), ['@', '.',
             '@'
                          ]),
    ((1,1), ['.', '.', '@',
             '@',      '@',
             '@', '@', '@'])
])
def test_arround(position, values, lines):
    diagram = Diagram.from_lines(lines)
    assert diagram.arround(position) == values

def test_accessible(lines):
    diagram = Diagram.from_lines(lines)
    assert diagram.is_accessible(2, 0)
    assert diagram.is_accessible(3, 0)
    assert diagram.is_accessible(8, 9)
    assert not diagram.is_accessible(0, 0)

def test_remove_accessible(lines):
    diagram = Diagram.from_lines(lines)
    diagram.remove_accessible()

    diagram2 = Diagram.from_lines(read_test_input("""
.......@..
.@@.@.@.@@
@@@@@...@@
@.@@@@..@.
.@.@@@@.@.
.@@@@@@@.@
.@.@.@.@@@
..@@@.@@@@
.@@@@@@@@.
....@@@...
"""))
    assert diagram2 == diagram

def test_all_removable_rolls(lines):
    assert all_removable_rolls(lines) == 43
