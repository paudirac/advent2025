from math import sqrt
import pytest
from utils import read_test_input
from advent2025.playground import (
    product_sizes_3_largest_circuits,
    JunctionBox,
    BoxesList,
    Connection,
    Circuit,
    Playground,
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
def playground(example_lines):
    return Playground.from_lines(example_lines)


@pytest.fixture
def boxes(playground):
    return playground.boxes()


@pytest.fixture
def box_1():
    return JunctionBox.from_spec('162,817,812')


@pytest.fixture
def box_2():
    return JunctionBox.from_spec('425,690,689')


def test_product_sizes_3_largest_circuits(example_lines):
    assert product_sizes_3_largest_circuits(example_lines, connected=10) == 40


def test_junctionbox_from_spec(box_1):
    assert box_1.x == 162
    assert box_1.y == 817
    assert box_1.z == 812

    
def test_boxes_list(boxes):
    assert len(boxes) == 20
    assert all(isinstance(box, JunctionBox) for box in boxes)

    
def test_connection(box_1, box_2):
    connection = Connection(box_1, box_2)
    dx = box_2.x - box_1.x
    dy = box_2.y - box_1.y
    dz = box_2.z - box_1.z
    assert connection.d2() >= 0
    assert connection.d2() == dx * dx + dy * dy + dz * dz


def test_boxes_connections_connect_all_but_themselves(boxes):
    connections = boxes.connections()
    assert len(connections) == len(boxes) * (len(boxes) - 1)


def test_boxes_connections_shortest(boxes, box_1, box_2):
    connections = boxes.connections()
    sorted_conections = sorted(connections)
    assert sorted_conections[0] == Connection(box_1, box_2)
    assert len(connections) == len(boxes) * (len(boxes) - 1)

@pytest.mark.skip
def test_circuit(box_1, box_2):
    circuit = Circuit()
    box_1.attach_to(circuit)
    assert box_1.circuit == circuit
    assert box_2.circuit is None
    box_2.attach_to(circuit)
    assert box_2.circuit == circuit
    assert len(circuit) == 2


def test_playground(playground, box_1, box_2):
    assert len(playground.circuits) == 20
    assert all(len(circuit) == 1 for circuit in playground.circuits)
    assert sum(1 for circuit in playground.circuits if len(circuit) == 1) == 20

def test_playground_connect_shortest(playground, box_1, box_2):
    playground.connect(n=1)
    assert sum(1 for circuit in playground.circuits if len(circuit) == 2) == 1
    assert sum(1 for circuit in playground.circuits if len(circuit) == 1) == 18
    assert sum(1 for circuit in playground.circuits if len(circuit) == 0) == 1

    playground.connect(n=2)
    assert sum(1 for circuit in playground.circuits if len(circuit) == 3) == 1
    assert sum(1 for circuit in playground.circuits if len(circuit) == 1) == 17
    assert sum(1 for circuit in playground.circuits if len(circuit) == 0) == 2


def test_after_10_shortest_connections(playground):
    playground.connect(n=10)
    log.debug(f'{playground.circuits=}')
    assert sum(1 for circuit in playground.circuits if len(circuit) > 0) == 11
    assert sum(1 for circuit in playground.circuits if len(circuit) == 5) == 1
    assert sum(1 for circuit in playground.circuits if len(circuit) == 4) == 1
    assert sum(1 for circuit in playground.circuits if len(circuit) == 2) == 2
    assert sum(1 for circuit in playground.circuits if len(circuit) == 1) == 7

    sorted_circuits = list(sorted(playground.circuits, reverse=True))
    assert len(sorted_circuits[0]) == 5
    assert len(sorted_circuits[1]) == 4
    assert len(sorted_circuits[2]) == 2
    assert len(sorted_circuits[3]) == 2
    assert len(sorted_circuits[4]) == 1
    assert len(sorted_circuits[5]) == 1
    assert len(sorted_circuits[6]) == 1
    assert len(sorted_circuits[7]) == 1
    assert len(sorted_circuits[8]) == 1
    assert len(sorted_circuits[9]) == 1
    assert len(sorted_circuits[10]) == 1
    assert len(sorted_circuits[11]) == 0
    assert len(sorted_circuits[12]) == 0
    assert len(sorted_circuits[13]) == 0
    assert len(sorted_circuits[14]) == 0
    assert len(sorted_circuits[15]) == 0
    assert len(sorted_circuits[16]) == 0
    assert len(sorted_circuits[17]) == 0
    assert len(sorted_circuits[18]) == 0
    assert len(sorted_circuits[19]) == 0

