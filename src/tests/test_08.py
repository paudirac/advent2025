from math import sqrt
import pytest
from utils import read_test_input
from advent2025.playground import (
    product_sizes_3_largest_circuits,
    JunctionBox,
    BoxesList,
    Connection,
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


@pytest.fixture
def boxes(example_lines):
    return BoxesList.from_lines(example_lines)


@pytest.mark.skip
def test_product_sizes_3_largest_circuits(example_lines):
    assert product_sizes_3_largest_circuits(example_lines) == 40


def test_junctionbox_from_spec():
    box = JunctionBox.from_spec('162,817,812')
    assert box.x == 162
    assert box.y == 817
    assert box.z == 812

    
def test_boxes_list(boxes):
    assert len(boxes) == 20
    assert all(isinstance(box, JunctionBox) for box in boxes)

    
def test_connection():
    box_1 = JunctionBox.from_spec('162,817,812')
    box_2 = JunctionBox.from_spec('425,690,689')
    connection = Connection(box_1, box_2)
    dx = box_2.x - box_1.x
    dy = box_2.y - box_1.y
    dz = box_2.z - box_1.z
    assert connection.d2() >= 0
    assert connection.d2() == dx * dx + dy * dy + dz * dz


def test_boxes_list_distances(boxes):
    box_1 = JunctionBox.from_spec('162,817,812')
    box_2 = JunctionBox.from_spec('425,690,689')
    distances = boxes.distances2()
    min_distance = min(d for d,_ in distances)
    assert min_distance == Connection(box_1, box_2).d2()

