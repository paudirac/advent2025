from dataclasses import dataclass
from functools import reduce
import logging


log = logging.getLogger(__name__)


def add(x, y): return x + y
def dot(x, y): return x * y

@dataclass
class Column:
    column: int
    data: list[str]

    @classmethod
    def from_list(cls, column: int, data):
        return cls(column=column, data=data)

    def total(self):
        op = add if self.data[-1] == '+' else dot
        def reducer(x, y):
            return op(x, y)
        return reduce(reducer, map(int, self.data[:-1]))

@dataclass
class Worksheet:
    columns: list[Column]

    @classmethod
    def from_lines(cls, lines):
        columns = dict()
        for line in lines:
            for col, val in enumerate(line.split()):
                if col not in columns:
                    columns[col] = []
                columns[col].append(val)
        return cls(columns=[Column.from_list(column=i, data=vals) for i, vals in columns.items()])

    def __len__(self):
        return len(self.columns)

    def column(self, col):
        return self.columns[col]

    def grand_total(self):
        return sum(col.total() for col in self.columns)


def parse_problems(lines):
    return Worksheet.from_lines(lines)

def grand_total(lines):
    worksheet = parse_problems(lines)
    return worksheet.grand_total()
