from dataclasses import dataclass, field
from functools import lru_cache
import logging
import typing


log = logging.getLogger(__name__)


def product_sizes_3_largest_circuits(lines, connected=1000):
    playground = Playground.from_lines(lines)

    def stop():
        return sum(1 for circuit in playground.circuits if len(circuit) > 0) == connected

    while True:
        playground.connect_shortest()
        if stop():
            break
    sorted_circuits = sorted(playground.circuits, reverse=True)
    a, b, c, *rest = sorted_circuits
    return len(a) * len(b) * len(c)


@dataclass
class JunctionBox:
    x: int
    y: int
    z: int
    circuit: typing.Optional['Circuit'] = field(default=None, compare=False)

    @classmethod
    def from_spec(cls, spec):
        sx, sy, sz = spec.split(',')
        return cls(x=int(sx), y=int(sy), z=int(sz))

    def attach_to(self, circuit: 'Circuit'):
        if self.circuit is not None:
            self.circuit.detach(self)
        circuit.attach(self)
        self.circuit = circuit

    def connected(self, other):
        if not isinstance(other, JunctionBox):
            raise TypeError(f'{type(other)}')
        if self.circuit is None or other.circuit is None:
            return False
        return self.circuit == other.circuit

@lru_cache    
def d2(ax, ay, az, bx, by, bz):
    dx = (ax - bx)
    dy = (ay - by)
    dz = (az - bz)
    return dx*dx + dy*dy + dz*dz


@dataclass
class BoxesList:
    _boxes: list[JunctionBox]

    @classmethod
    def from_lines(cls, lines):
        boxes = [JunctionBox.from_spec(spec) for spec in lines]
        return cls(_boxes=boxes)

    def __len__(self):
        return len(self._boxes)

    def __iter__(self):
        return iter(self._boxes)

    def connections(self):
        pairs = [(box_a, box_b) for box_a in self for box_b in self if box_a != box_b and not box_a.connected(box_b)]
        return [Connection(*pair) for pair in pairs]


@dataclass
class Connection:
    box_a: JunctionBox
    box_b: JunctionBox

    @classmethod
    def from_boxes(cls, box_a: JunctionBox, box_b: JunctionBox) -> 'Connection':
        return cls(box_a=box_a, box_b=box_b)

    def d2(self):
        return d2(self.box_a.x, self.box_a.y, self.box_a.z, self.box_b.x, self.box_b.y, self.box_b.z)

    def __lt__(self, other):
        if not isinstance(other, Connection):
            raise TypeError(f'Not suported type: {type(other)}')
        return self.d2() < other.d2()

    def merge_circuits(self):
        circuit_a = self.box_a.circuit
        if circuit_a is None:
            raise Exception('Detached box: {self.box_a}')
        circuit_b = self.box_b.circuit
        if circuit_b is None:
            raise Exception('Detached box: {self.box_b}')
        for box in circuit_b:
            box.attach_to(circuit_a)


@dataclass
class Circuit:
    boxes: list[JunctionBox] = field(default_factory=list)

    def attach(self, box):
        self.boxes.append(box)

    def detach(self, box):
        self.boxes.remove(box)

    def __len__(self):
        return len(self.boxes)

    def __iter__(self):
        return iter(self.boxes)

    def __repr__(self):
        return f'Circuit({len(self.boxes)})'

    def __lt__(self, other):
        if not isinstance(other, Circuit):
            raise TypeError(f'{type(other)}')
        return len(self) < len(other)


@dataclass
class Playground:
    circuits: list[Circuit]

    @classmethod
    def from_lines(cls, lines):
        boxes = BoxesList.from_lines(lines)
        circuits = []
        for box in boxes:
            circuit = Circuit()
            box.attach_to(circuit)
            circuits.append(circuit)
        return cls(circuits=circuits)

    def boxes(self):
        boxes = [box for circuit in self.circuits for box in circuit]
        return BoxesList(_boxes=boxes)

    def connect_shortest(self):
        boxes = self.boxes()
        connections = boxes.connections()
        sorted_connections = sorted(connections)
        closest_conn = sorted_connections[0]
        closest_conn.merge_circuits()
        
