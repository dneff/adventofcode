"""
Advent of Code 2026 - Day 3: Foggy Forest
https://adventofcode.com/2026/day/3

The map is a grid where each position either contains a tree (#) or just ground (.). Your job is to count
the number of times that four trees occur exactly at the four corners of a grid-aligned square.

Part 1: Analyze your map of all the trees in the area. How many squares does the map contain?

"""

import os
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(SCRIPT_DIR, "../../"))

from aoc_helpers import AoCInput, AoCUtils  # noqa: E402

INPUT_FILE = AoCInput.input_path(__file__)


def tree_positions(grid):
    """Return a set of (x, y) positions of trees in the grid."""
    return {(x, y) for y, row in enumerate(grid) for x, cell in enumerate(row) if cell == "#"}

def solve():
    """Count grid-aligned squares with a tree at all four corners."""
    lines = AoCInput.read_lines(INPUT_FILE)
    trees = tree_positions(lines)
    max_trees_x = max(x for x, y in trees)
    max_trees_y = max(y for x, y in trees)

    # for each tree, check if it is the top-left corner of a square with trees at all four corners
    # check every possible size of square from x,y to min(max_trees_x, max_trees_y)
    squares = 0
    for x, y in trees:
        for size in range(1, min(max_trees_x - x, max_trees_y - y) + 1):
            if (x + size, y) in trees and (x, y + size) in trees and (x + size, y + size) in trees:
                squares += 1

    return squares


if __name__ == "__main__":
    AoCUtils.print_solution(AoCUtils.part_number(__file__), solve())
