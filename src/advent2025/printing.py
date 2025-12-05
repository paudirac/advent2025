from dataclasses import dataclass
from pydoc import classname
import logging


log = logging.getLogger(__name__)


def accessible_rolls(lines):
    return None


@dataclass
class Diagram:
    locations: list[str]
    dimensions: tuple[int, int]

    @classmethod
    def from_lines(cls, lines) -> 'Diagram':
        lines = list(lines)
        J = len(lines)
        I = len(lines[0])
        return cls(locations=''.join(lines), dimensions=(I,J))

    def __str__(self):
        I,J = self.dimensions
        s = ''
        for j in range(J):
            for i in range(I):
                s += self.locations[J * j + i]
            s += '\n'
        return s
