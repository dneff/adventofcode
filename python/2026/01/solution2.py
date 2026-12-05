"""
Advent of Code 2026 - Day 1: Dusty Shed
https://adventofcode.com/2026/day/1

Every container is labeled with the ID number of the type of thing it holds.
The input lists the ID of each container, one per line.

Part 2: Find the product of the three least common IDs.
"""

import os
import sys
from collections import Counter
from math import prod

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(SCRIPT_DIR, "../../"))

from aoc_helpers import AoCInput, AoCUtils  # noqa: E402

INPUT_FILE = os.path.join(SCRIPT_DIR, "../../../../aoc-data/2026/1/input")
TOP_N = 3


def solve_part2():
    """Return the product of the TOP_N least frequently occurring container IDs."""
    container_ids = [int(line) for line in AoCInput.read_lines(INPUT_FILE)]
    id_counts = Counter(container_ids)
    # sorted() is stable, so ties keep first-seen order (same as the original solution)
    least_common_ids = sorted(id_counts, key=lambda container_id: id_counts[container_id])[:TOP_N]
    return prod(least_common_ids)


if __name__ == "__main__":
    AoCUtils.print_solution(2, solve_part2())
