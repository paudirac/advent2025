import pytest
from utils import read_test_input

from advent2025.ids import (
    ranges,
    Range,
    is_valid_id,
    add_up_all_invalid_ids,
    substrings,
)


example = """
11-22,95-115,998-1012,1188511880-1188511890,222220-222224,1698522-1698528,446443-446449,38593856-38593862,565653-565659,824824821-824824827,2121212118-2121212124
"""


@pytest.fixture
def example_input():
    return read_test_input(example)

def test_(example_input):
    assert len(ranges(example_input)) == 11


@pytest.mark.parametrize('theid, is_valid', [
    ('0101', False),
    ('101', True),
    ('11', False),
    ('12', True),
    ('13', True),
    ('14', True),
    ('15', True),
    ('16', True),
    ('17', True),
    ('18', True),
    ('19', True),
    ('20', True),
    ('21', True),
    ('22', False),
    ('99', False),
    ('111', False),
    ('999', False),
    ('1010', False),
    ('1188511885', False),
])
def test_is_valid_id(theid, is_valid):
    assert is_valid_id(theid) == is_valid


# @pytest.mark.parametrize('r, invalids', [
#     (Range.from_spec('11-22'), [11, 22]),
#     (Range.from_spec('95-115'), [99,]),
# ])
# def test_range(r, invalids):
#     assert r.invalids() == invalids


def test_add_up_all_invalid_ids(example_input):
    assert add_up_all_invalid_ids(example_input) == 4174379265
