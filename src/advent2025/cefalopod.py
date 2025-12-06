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
        data = self.data[:-1]
        log.debug(f'{self.column=} {self.data[-1]} {data=}')
        return reduce(reducer, data)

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
                try:
                    columns[col].append(int(val))
                except:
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


class RtlWorksheet(Worksheet):

    @classmethod
    def from_lines(cls, lines):
        lines = list(lines)
        columns = dict()
        temp_columns = dict()
        l = max(len(line) for line in lines)
        column_ranges = ranges(lines[-1], l)
        for i in range(len(column_ranges)):
            columns[i] = []
            temp_columns[i] = []

        def try_int(c): return c
            # try:
            #     return int(c)
            # except:
            #     return 0 # No hi ha cap 0 al dataset
            
        for line in lines[:-1]:
            for i, (s,e) in enumerate(column_ranges):
                temp_columns[i].append([try_int(c) for c in line[s:e]])

        log.debug(f'{temp_columns=}')
        log.debug(f'{columns=}')
        log.debug('======================')

        for i in range(len(columns)):
            log.debug(f'{i=}')
            col_i = temp_columns[i]
            log.debug(f'{i=} {col_i=}')
            n_numbers = len(col_i[0])
            log.debug(f'{i=} {n_numbers=}')
            nums = ['' for _ in range(n_numbers)]
            log.debug(f'{i=} {nums=}')
            for row in col_i:
                for j in range(n_numbers):
                    nums[j] += row[j]
            log.debug(f'{i=} {col_i=}')
            log.debug(f'{i=} {nums=}')
            nums = [int(s) for s in nums]
            log.debug(f'{i=} {nums=}')
            columns[i] = nums

        log.debug(f'{columns=}')
        for i, (s, _) in enumerate(column_ranges):
            columns[i].append(lines[-1][s])

        log.debug(f'{columns=}')
         
        return cls(columns=[Column.from_list(column=i, data=vals) for i, vals in columns.items()])


def rtl_grand_total(lines):
    rtl_worksheet = RtlWorksheet.from_lines(lines)
    return rtl_worksheet.grand_total()


def ranges(s, l):
    rgs = []
    start = 0
    for i in range(1, len(s)):
        if s[i] in ['+', '*']:
            rgs.append((start, i - 1))
            start = i
    rgs.append((start, l))
    return rgs
