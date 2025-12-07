from dataclasses import dataclass
from pydoc import classname
import logging


log = logging.getLogger(__name__)


def accessible_rolls(lines):
    diagram = Diagram.from_lines(lines)
    return diagram.count_accessible()

def all_removable_rolls(lines):
    diagram = Diagram.from_lines(lines)
    count = 0
    while diagram.count_accessible() > 0:
        count += diagram.count_accessible()
        diagram.remove_accessible()
        #print(diagram)
    return count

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
                s += self[i,j]
            s += '\n'
        return s

    def __getitem__(self, key):
        i, j = key
        I, J = self.dimensions
        if i < 0:
            raise IndexError(f'i < 0: {i}')
        if i > I - 1:
            raise IndexError(f'i > {I}: {i}')
        if j < 0:
            raise IndexError(f'j < 0: {j}')
        if j > J - 1:
            raise IndexError(f'j > {J}: {j}')
        return self.locations[I*j + i]

    def __setitem__(self, key, value):
        i, j = key
        _, J = self.dimensions
        self.locations = self.locations[:J*j + i] + value + self.locations[J*j + i + 1:]

    def arround(self, key):
        i, j = key
        def _or_none(i, j):
            try:
                _ = self[i, j]
                return i,j
            except IndexError:
                return None
        indexes = [_or_none(ii, jj) for jj in [j - 1, j, j + 1]
                   for ii in [i - 1, i, i + 1] if not (ii == i and jj == j)]
        return [self[index] for index in indexes if index is not None]

    def is_accessible(self, *key):
        neighbours = self.arround(key)
        if self[key] == '.':
            return False
        return sum(1 for n in neighbours if n == '@') < 4

    def count_accessible(self):
        I, J = self.dimensions
        return sum(1 for i in range(I) for j in range(J) if self.is_accessible(i, j))

    def remove_accessible(self):
        I, J = self.dimensions
        to_remove = [(i, j) for i in range(I) for j in range(J) if self.is_accessible(i, j)]
        for key in to_remove:
            self[key] = '.'
