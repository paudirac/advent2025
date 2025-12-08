from dataclasses import dataclass
import logging


log = logging.getLogger(__name__)


def product_sizes_3_largest_circuits(lines):
    return None


@dataclass
class JunctionBox:
    x: int
    y: int
    z: int

    @classmethod
    def from_spec(cls, spec):
        sx, sy, sz = spec.split(',')
        return cls(x=int(sx), y=int(sy), z=int(sz))

    
def d2(box_a, box_b):
    dx = (box_a.x - box_b.x)
    dy = (box_a.y - box_b.y)
    dz = (box_a.z - box_b.z)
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

    def distances2(self):
        pairs = [(box_a, box_b) for box_a in self for box_b in self if box_a != box_b]
        return [(d2(*pair), pair) for pair in pairs]


@dataclass
class Connection:
    box_a: JunctionBox
    box_b: JunctionBox

    @classmethod
    def from_boxes(cls, box_a: JunctionBox, box_b: JunctionBox) -> 'Connection':
        return cls(box_a=box_a, box_b=box_b)

    def d2(self):
        return d2(self.box_a, self.box_b)
