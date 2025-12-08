import pytest
from utils import read_test_input
from advent2025.playground import (
    product_sizes_3_largest_circuits,
    JunctionBox,
    BoxesList,
)
import logging


log = logging.getLogger(__name__)


@pytest.fixture
def example_lines():
    return read_test_input("""
162,817,812
57,618,57
906,360,560
592,479,940
352,342,300
466,668,158
542,29,236
431,825,988
739,650,466
52,470,668
216,146,977
819,987,18
117,168,530
805,96,715
346,949,466
970,615,88
941,993,340
862,61,35
984,92,344
425,690,689
""")

@pytest.mark.skip
def test_product_sizes_3_largest_circuits(example_lines):
    assert product_sizes_3_largest_circuits(example_lines) == 40


def test_junctionbox_from_spec():
    box = JunctionBox.from_spec('162,817,812')
    assert box.x == 162
    assert box.y == 817
    assert box.z == 812

    
def test_boxes_list(example_lines):
    boxes = BoxesList.from_lines(example_lines)
    assert len(boxes) == 20
    assert all(isinstance(box, JunctionBox) for box in boxes)
