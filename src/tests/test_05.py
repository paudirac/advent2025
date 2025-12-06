import pytest
from utils import read_test_input
from advent2025.cafeteria import (
    count_fresh_ingredients,
    IngredientsList,
    count_all_fresh_ingredients,
    Range,
)
import logging


log = logging.getLogger(__name__)


@pytest.fixture
def lines():
    return read_test_input("""
3-5
10-14
16-20
12-18

1
5
8
11
17
32
""")

def test_ingrdient_list(lines):
    ingredients = IngredientsList.from_lines(lines)
    assert len(ingredients.ranges) == 4
    assert len(ingredients.ingredients) == 6
    assert len(ingredients.fresh()) == 3

    
def test_count_fresh_ingredients(lines):
    assert count_fresh_ingredients(lines) == 3

    
def test_count_all_fresh_ingredients(lines):
    assert count_all_fresh_ingredients(lines) == 14

    
@pytest.fixture
def r3_5(): return Range.from_line('3-5')
@pytest.fixture
def r10_14(): return Range.from_line('10-14')
@pytest.fixture
def r12_18(): return Range.from_line('12-18')
@pytest.fixture
def r16_20(): return Range.from_line('16-20')


def test_order(r3_5, r10_14, r12_18, r16_20):
    assert r3_5 < r10_14
    assert r10_14 < r12_18
    assert r12_18 < r16_20

    
def test_sum(r3_5, r10_14, r12_18, r16_20):
    r10_18 = Range.from_line('10-18')
    assert r10_14 + r12_18 == r10_18
    assert r10_18 + r16_20 == Range.from_line('10-20')
    assert r10_14 + r12_18 + r16_20 == Range.from_line('10-20')
    with pytest.raises(ArithmeticError):
        r3_5 + r10_14

    assert r3_5 + r3_5 == r3_5
    assert r10_14 + r12_18 + r16_20 == r10_14 + r12_18 + r16_20
    assert len(Range.from_line('1-1')) == 1
    assert Range.from_line('1-1') + Range.from_line('1-1') == Range.from_line('1-1')

    assert Range.from_line('1-10') + Range.from_line('2-8') == Range.from_line('1-10')
