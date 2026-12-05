"""
Advent of Code 2026 - Day 1: Dusty Shed
https://adventofcode.com/2026/day/1

Every container is labeled with the ID number of the type of thing it holds.
The input lists the ID of each container, one per line.

Part 1: Find the product of the three most common IDs.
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


def solve_part1():
    """Return the product of the TOP_N most frequently occurring container IDs."""
    container_ids = [int(line) for line in AoCInput.read_lines(INPUT_FILE)]
    id_counts = Counter(container_ids)
    most_common_ids = [container_id for container_id, _ in id_counts.most_common(TOP_N)]
    return prod(most_common_ids)


if __name__ == "__main__":
    AoCUtils.print_solution(1, solve_part1())
