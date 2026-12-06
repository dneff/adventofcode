"""
Advent of Code 2026 - Day 3: Foggy Forest
https://adventofcode.com/2026/day/3

The map is a grid where each position either contains a tree (#) or just ground (.). Your job is to count
the number of times that four trees occur exactly at the four corners of a grid-aligned square.

As you're finishing your analysis, one of the Elves points out that the local afforestation protocols
don't actually require that the trees be planted in a grid-aligned way. The resulting squares might be rotated!

Part 2: Analyze your map of all the trees in the area. Allowing for rotated squares,
how many squares does the map contain?

"""

import os
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(SCRIPT_DIR, "../../"))

from aoc_helpers import AoCInput, AoCUtils  # noqa: E402

INPUT_FILE = os.path.join(SCRIPT_DIR, "../../../../aoc-data/2026/3/input")


def tree_positions(grid):
    """Return a set of (x, y) positions of trees in the grid."""
    return {(x, y) for y, row in enumerate(grid) for x, cell in enumerate(row) if cell == "#"}

def is_canonical_side(dx, dy):
    """
    Return True if the side vector (dx, dy) points east or between east and south, excluding south itself.

    Coordinates are grid coordinates: x grows to the right and y grows downward. Going around any square,
    its four side vectors are v, v turned 90 degrees, -v, and v turned 270 degrees. This half-open
    quarter-turn of directions contains exactly one of the four, so each square has exactly one
    canonical side direction.
    """
    return dx > 0 and dy >= 0


def find_rotated_squares(trees):
    """
    Return the number of squares, of any rotation, that have a tree at all four corners.

    Each pair of trees is a candidate side of a square. A square is counted only from its one side
    whose start-to-end vector is canonical (see is_canonical_side), and only by turning that side
    clockwise to find the other two corners. With those two rules, each square is counted once.

    Runs in O(n^2) for n trees.
    """
    tree_list = list(trees)
    tree_set = set(trees)
    square_count = 0

    for i, tree_a in enumerate(tree_list):
        for tree_b in tree_list[i + 1:]:
            start, end = tree_a, tree_b
            side_dx = end[0] - start[0]
            side_dy = end[1] - start[1]

            # The pair is unordered, so try it in both directions before giving up on it.
            if not is_canonical_side(side_dx, side_dy):
                start, end = end, start
                side_dx, side_dy = -side_dx, -side_dy
                if not is_canonical_side(side_dx, side_dy):
                    continue

            # Turning (dx, dy) clockwise on screen (y downward) gives (-dy, dx).
            # Moving both ends of the side by that vector gives the opposite side.
            offset_x, offset_y = -side_dy, side_dx
            far_start = (start[0] + offset_x, start[1] + offset_y)
            far_end = (end[0] + offset_x, end[1] + offset_y)

            if far_start in tree_set and far_end in tree_set:
                square_count += 1

    return square_count

def solve_part2():
    """Solve part 2: count squares of trees at any rotation."""
    lines = AoCInput.read_lines(INPUT_FILE)
    trees = tree_positions(lines)
    return find_rotated_squares(trees)


if __name__ == "__main__":
    AoCUtils.print_solution(2, solve_part2())
