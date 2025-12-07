from dataclasses import dataclass
import logging


log = logging.getLogger(__name__)


def count_beam_splits(lines):
    return None


@dataclass
class Manifold:
    locations: str
    dimensions: tuple[int, int]

    @classmethod
    def from_lines(cls, lines) -> 'Manifold':
        lines = list(lines)
        J = len(lines)
        I = len(lines[0])
        return cls(locations=''.join(lines), dimensions=(I,J))

    def draw(self, output):
        output.write(str(self))

    def __str__(self) -> str:
        I,J = self.dimensions
        s = ''
        for j in range(J):
            for i in range(I):
                s += self[i,j]
            s += '\n'
        return s

    def __getitem__(self, key) -> str:
        i, j = key
        I, _ = self.dimensions
        index = I*j + i
        return self.locations[index]

