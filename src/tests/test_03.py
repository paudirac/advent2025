import pytest
from utils import read_test_input
from advent2025.lobby import (
    read_banks,
    largest,
    total_output_joltage,
    total_largest_joltage,
)
import logging


log = logging.getLogger(__name__)


@pytest.fixture
def example_input():
    return read_test_input("""
987654321111111
811111111111119
234234234234278
818181911112111
""")

def test_input_len(example_input):
    banks = read_banks(example_input)
    assert len(banks) == 4


@pytest.mark.parametrize('spec, winner', [
    ('987654321111111', (9, 0)),
    ('811111111111119', (9, 14)),
    ('234234234234278', (8, 14)),
    ('818181911112111', (9, 6)),
])
def test_largest(spec, winner):
    nums = [int(c) for c in spec]
    assert largest(nums) == winner

@pytest.mark.parametrize('spec, max_joltage', [
    ('987654321111111', 98),
    ('811111111111119', 89),
    ('234234234234278', 78),
    ('818181911112111', 92),
])
def test_max_joltage(spec, max_joltage):
    bank = read_banks([spec])[0]
    assert bank.max_joltage() == max_joltage


def test_total_output_joltage(example_input):
    assert total_output_joltage(example_input) == 357

@pytest.mark.parametrize('spec, max_joltage', [
    ('987654321111111', 987654321111),
    ('811111111111119', 811111111119),
    ('234234234234278', 434234234278),
    ('818181911112111', 888911112111),
])
def test_largest_joltage(spec, max_joltage):
    bank = read_banks([spec])[0]
    assert bank.largest_joltage() == max_joltage


def test_total_largest_joltage(example_input):
    assert total_largest_joltage(example_input) == 3121910778619
