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
