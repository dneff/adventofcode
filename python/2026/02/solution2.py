"""
Advent of Code 2026 - Day 2: Fulminating Farmland
https://adventofcode.com/2026/day/2

A farming robot travels along a line of colored waypoints laid out in the repeating
pattern red, orange, yellow, green, blue, violet (roygbv roygbv ...).

The puzzle input is the robot's program: a string of color letters. For each letter,
the robot moves forward to the next waypoint of that color. Moving to the same color
it is already on means a full trip around the cycle (6 steps).

Part 2: Rearrange the program's instructions to maximize the total distance traveled.
"""

import os
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(SCRIPT_DIR, "../../"))

from aoc_helpers import AoCInput, AoCUtils  # noqa: E402

INPUT_FILE = os.path.join(SCRIPT_DIR, "../../../../aoc-data/2026/2/input")

COLOR_CYCLE = "roygbv"
STARTING_COLOR = "r"


def steps_to_next(current_color, target_color):
    """Return the steps forward from current_color to the next waypoint of target_color.

    The result is always 1..len(COLOR_CYCLE); the same color counts as a full lap.
    """
    offset = COLOR_CYCLE.index(target_color) - COLOR_CYCLE.index(current_color)
    return (offset - 1) % len(COLOR_CYCLE) + 1


def total_distance(program, starting_color=STARTING_COLOR):
    """Return the total distance traveled by running program from starting_color."""
    distance = 0
    current_color = starting_color
    for target_color in program:
        distance += steps_to_next(current_color, target_color)
        current_color = target_color
    return distance


def longest_arrangement(program, starting_color=STARTING_COLOR):
    """Reorder program's instructions so the robot travels as far as possible.

    Repeating the current color is the longest move (a full lap), and stepping one
    color *backward* in the cycle is the next longest. So: run every instruction for
    the starting color first, then each remaining color going backward around the
    cycle (from red: r, v, b, g, y, o).
    """
    reversed_cycle = COLOR_CYCLE[::-1]
    start = reversed_cycle.index(starting_color)
    visit_order = reversed_cycle[start:] + reversed_cycle[:start]
    return sorted(program, key=visit_order.index)


def solve_part2():
    """Return the greatest distance any reordering of the puzzle-input program can travel."""
    program = AoCInput.read_file(INPUT_FILE).strip()
    return total_distance(longest_arrangement(program))


if __name__ == "__main__":
    AoCUtils.print_solution(2, solve_part2())
