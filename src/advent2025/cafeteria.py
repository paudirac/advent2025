from dataclasses import dataclass
from decimal import InvalidOperation
import logging
from turtle import right


log = logging.getLogger(__name__)


def count_fresh_ingredients(lines):
    ingredients = IngredientsList.from_lines(lines)
    return len(ingredients.fresh())

def count_all_fresh_ingredients(lines):
    ingredients = IngredientsList.from_lines(lines)
    ranges = ingredients.ranges
    log.debug(f'{ranges=}')
    sorted_ranges = sorted(ranges)
    log.debug(f'{sorted_ranges=}')
    sorted_iterator = iter(sorted_ranges)
    grouped = []
    current_range = next(sorted_iterator)
    log.debug(f'{current_range=}')
    while (next_range := next(sorted_iterator, None)) is not None:
        log.debug(f'{next_range=}')
        try:
            log.debug(f'{current_range=} {next_range=}')
            current_range = current_range + next_range
        except:
            grouped.append(current_range)
            current_range = next_range
    grouped.append(current_range)
    log.debug(f'{grouped=}')
    return sum(len(r) for r in grouped)

@dataclass
class Range:
    left: int
    right: int

    @classmethod
    def from_line(cls, line):
        left, right = line.split('-')
        return cls(left=int(left), right=int(right))

    def __contains__(self, item):
        return self.left <= item <= self.right

    def expand(self):
        return range(self.left, self.right + 1)

    def __len__(self):
        return self.right - self.left + 1

    def overlap(self, other):
        if not isinstance(other, Range):
            raise TypeError(f"Invalid type: {type(other)}")
        l, r = self.left, self.right
        L, R = other.left, other.right
        if l <= L:
            return l <= L <= r <= R
        if L < l:
            return L <= l <= R <= r
        return False

    def __repr__(self):
        return f'{self.left}-{self.right}'

    def __lt__(self, other):
        if not isinstance(other, Range):
            raise TypeError(f'Bad type: {other} should be a Range')
        return self.left < other.left

    def __add__(self, other):
        if not isinstance(other, Range):
            raise TypeError(f'Bad type: {other} should be a Range')
        if self > other:
            return other + self
        if self.right < other.left:
            raise ArithmeticError("Non overlapping Ranges")
        if other.left <= self.right:
            return Range.from_line(f'{self.left}-{other.right}')

    
@dataclass
class IngredientsList:
    ranges: list[Range]
    ingredients: list[int]

    @classmethod
    def from_lines(cls, lines):
        ranges = []
        ingredients = []
        for line in lines:
            try:
                ranges.append(Range.from_line(line))
            except:
                pass
            try:
                ingredients.append(int(line))
            except:
                pass
        return cls(ranges=ranges, ingredients=ingredients)

    def fresh(self):
        return [ingredient for ingredient in self.ingredients if self.is_fresh(ingredient)]

    def is_fresh(self, ingredient):
        return any(ingredient in fresh_range for fresh_range in self.ranges)
    
