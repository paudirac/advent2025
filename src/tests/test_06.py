import pytest
from utils import read_test_input
from advent2025.cefalopod import (
    parse_problems,
)
import logging


log = logging.getLogger(__name__)


@pytest.fixture
def example_lines():
    return read_test_input("""
123 328  51 64 
 45 64  387 23 
  6 98  215 314
*   +   *   +
""")


def test_worksheet_length(example_lines):
    worksheet = parse_problems(example_lines)
    assert len(worksheet) == 4
