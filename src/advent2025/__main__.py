"""Advent2024 main."""

import sys
from utils import get_logger, read_input
from advent2025 import (
    safe,
    ids,
    lobby,
    printing,
    cafeteria,
    cefalopod,
    tachyon,
    playground,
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
        #'2-1': ids.add_up_all_invalid_ids,
        '2-2': ids.add_up_all_invalid_ids,
        '3-1': lobby.total_output_joltage,
        '3-2': lobby.total_largest_joltage,
        '4-1': printing.accessible_rolls,
        '4-2': printing.all_removable_rolls,
        '5-1': cafeteria.count_fresh_ingredients,
        '5-2': cafeteria.count_all_fresh_ingredients,
        '6-1': cefalopod.grand_total,
        '6-2': cefalopod.rtl_grand_total,
        '7-1': tachyon.count_beam_splits,
        '7-2': tachyon.count_beam_timelines,
        '8-1': playground.product_sizes_3_largest_circuits,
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
