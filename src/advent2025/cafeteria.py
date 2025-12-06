from dataclasses import dataclass

from utils import flatten


def count_fresh_ingredients(lines):
    ingredients = IngredientsList.from_lines(lines)
    return len(ingredients.fresh())

def count_all_fresh_ingredients(lines):
    ingredients = IngredientsList.from_lines(lines)
    ranges = ingredients.ranges
    return len(set(flatten(range.expand() for range in ranges)))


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
    
