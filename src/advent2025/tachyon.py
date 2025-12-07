from dataclasses import dataclass, field
import logging
import sys
import time

log = logging.getLogger(__name__)


def count_beam_splits(lines):
    manifold = Manifold.from_lines(lines)
    _, J = manifold.dimensions
    #manifold.draw(sys.stdout)
    for _ in range(J-1):
        #time.sleep(0.5)
        manifold.evolve()
        #manifold.draw(sys.stdout)
    return manifold.splits


@dataclass
class Manifold:
    locations: str
    dimensions: tuple[int, int]
    steps: int = field(default=0, compare=False)
    splits: int = field(default=0, compare=False)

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

    def __setitem__(self, key, value) -> None:
        i, j = key
        I, _ = self.dimensions
        self.locations = self.locations[:I*j + i] + value + self.locations[I*j + i + 1:]

    def evolve(self) -> None:
        self.steps += 1
        if self.steps == 1:
            sources = self.find('S', self.steps - 1)
            for _, (i, j) in sources:
                self[i, j+1] = '|'
        else:
            incoming_beams = self.find('|', self.steps - 1)
            for _, (i, j) in incoming_beams:
                if self[i, j+1] == '.':
                    self[i,j+1] = '|'
                if self[i, j+1] == '^':
                    self[i-1, j+1] = '|'
                    self[i+1, j+1] = '|'
                    self.splits += 1

    def is_beam_on_row(self, j):
        I,_ = self.dimensions
        row = self.locations[j*I:(j+1)*I]
        return '|' in row

    def find(self, s, j):
        I, _ = self.dimensions
        row = self.locations[j*I:(j+1)*I]
        found = []
        for i in range(I):
            if row[i] == s:
                found.append((s, (i, j)))
        return found
