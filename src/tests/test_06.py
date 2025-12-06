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


def test_fail():
    assert False
