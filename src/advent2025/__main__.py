"""Advent2024 main."""

import sys
from utils import get_logger, read_input
from advent2025 import (
    safe,
)

log = get_logger('advent2025')


def _input(lines):
    return '\n' + '\n'.join(lines)


def solver(day, puzzle):
    """Solver."""
    return {
        '0-0': lambda lines: 'Nothing',
        '1-1': safe.password,
        '1-2': safe.password_0x434C49434B,
        # '2-1': 
        # '2-2': 
        # '3-1': 
        # '3-2': 
        # '4-1': 
        # '4-2': 
        # '5-1': 
        # '5-2': 
        # '6-1': 
    }.get(f'{day}-{puzzle}', lambda _: 'SOLVER NOT FOUND')


def report(day, puzzle, result):
    """Report."""
    print(f'Result for {puzzle} of day {day}:{result}\n')


_, day, puzzle = sys.argv
log.debug(f'{day=} {puzzle=}')
lines = read_input(day)
result = solver(day, puzzle)(lines)
report(day, puzzle, result)

sys.exit(0)
