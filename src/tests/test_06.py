import pytest
from utils import read_test_input
from advent2025.cefalopod import (
    parse_problems,
    grand_total,
    rtl_grand_total,
    ranges,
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


@pytest.fixture
def worksheet(example_lines):
    return parse_problems(example_lines)

def test_worksheet_length(worksheet):
    assert len(worksheet) == 4

def test_worksheet_grand_total(worksheet):
    assert worksheet.grand_total() == 4277556

@pytest.mark.parametrize('col, total', [
    (0, 33210),
    (1, 490),
    (2, 4243455),
    (3, 401),
])
def test_worksheet_column(col, total, worksheet):
    assert worksheet.column(col).total() == total


def test_grand_total(example_lines):
    assert grand_total(example_lines) == 4277556

@pytest.mark.skip
def test_ranges():
    assert ranges('*..+...*.+..', 12) == [(0, 2), (3,6), (7, 8), (9, 11)]
    

def test_rtl_grand_total(example_lines):
    assert rtl_grand_total(example_lines) == 3263827
