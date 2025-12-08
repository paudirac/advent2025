from dataclasses import dataclass, field
from functools import lru_cache
import logging
import typing


log = logging.getLogger(__name__)


def product_sizes_3_largest_circuits(lines, connected=1000):
    playground = Playground.from_lines(lines)
    playground.connect(n=connected)
    sorted_circuits = list(sorted(playground.circuits, reverse=True))
    a, b, c, *rest = sorted_circuits
    log.debug(f'{[len(c) for c in sorted_circuits]}')
    return len(a) * len(b) * len(c)


@dataclass
class JunctionBox:
    x: int
    y: int
    z: int
    id: int = field(default=None, compare=False)
    circuit: typing.Optional['Circuit'] = field(default=None, compare=False)

    @classmethod
    def from_spec(cls, spec, id=None):
        sx, sy, sz = spec.split(',')
        return cls(x=int(sx), y=int(sy), z=int(sz), id=id)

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

    def __repr__(self):
        return f'Box({self.id})'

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
        boxes = [JunctionBox.from_spec(spec, id=i) for i, spec in enumerate(lines)]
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
        circuit_b = self.box_b.circuit

        if len(circuit_a) > len(circuit_b):
            for box in circuit_b:
                box.attach_to(circuit_a)
        else:
            for box in circuit_a:
                box.attach_to(circuit_b)

        # if circuit_a is None:
        #     raise Exception('Detached box: {self.box_a}')
        # if circuit_b is None:
        #     raise Exception('Detached box: {self.box_b}')

    @property
    def connected(self):
        return self.box_a.connected(self.box_b)

    def __repr__(self):
        return f'Connection({self.box_a.id}-{self.box_b.id}, {self.d2()})'

@dataclass
class Circuit:
    boxes: list[JunctionBox] = field(default_factory=list)
    id: typing.Optional[int] = None

    def attach(self, box):
        self.boxes.append(box)

    def detach(self, box):
        self.boxes.remove(box)

    def __len__(self):
        return len(self.boxes)

    def __iter__(self):
        return iter(self.boxes)

    def __repr__(self):
        return f'Circuit({self.id}, size={len(self.boxes)})'

    def __lt__(self, other):
        if not isinstance(other, Circuit):
            raise TypeError(f'{type(other)}')
        return len(self) < len(other)


@dataclass
class Playground:
    circuits: list[Circuit]
    sorted_connections: list[Connection]
    count: int = 0

    @classmethod
    def from_lines(cls, lines):
        boxes = BoxesList.from_lines(lines)
        circuits = []
        for i, box in enumerate(boxes):
            circuit = Circuit(id=i)
            box.attach_to(circuit)
            circuits.append(circuit)

        connections = boxes.connections()
        sorted_connections = list(sorted(connections))

        return cls(circuits=circuits, sorted_connections=sorted_connections)

    def boxes(self):
        boxes = [box for circuit in self.circuits for box in circuit]
        return BoxesList(_boxes=boxes)

    def connect_shortest(self):
        closest_conn = self.sorted_connections.pop(0)
        while closest_conn.connected:
            log.debug(f'attempt')
            closest_conn = self.sorted_connections.pop(0)
        closest_conn.merge_circuits()
        self.count += 1
        log.debug('connected')
        log.debug(f'{self.count}')

    def connect(self, n=10):
        while self.count < n:
            self.connect_shortest()
        
