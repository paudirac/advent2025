import pytest
from utils import read_test_input


@pytest.fixture
def example_input():
    return read_test_input("""
987654321111111
811111111111119
234234234234278
818181911112111
""")

def test_input_len(example_input):
    assert len(example_input) == 4
