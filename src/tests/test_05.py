import pytest
from utils import read_test_input
from advent2025.cafeteria import (
    count_fresh_ingredients,
    IngredientsList,
    count_all_fresh_ingredients,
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
