"""
Advent of Code 2026 - Day N: TITLE
https://adventofcode.com/2026/day/N

PUZZLE SUMMARY: the setup, the input format, and the puzzle's own terms for things.

Part N: QUESTION

SOLUTION METHOD:
A brief summary of the algorithm, and the key insight that makes it work.
"""

import os
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(SCRIPT_DIR, "../../"))

from aoc_helpers import AoCInput, AoCUtils  # noqa: E402

INPUT_FILE = AoCInput.input_path(__file__)


def solve():
    """Answer the puzzle question for this part."""
    lines = AoCInput.read_lines(INPUT_FILE)
    return len(lines)


if __name__ == "__main__":
    AoCUtils.print_solution(AoCUtils.part_number(__file__), solve())
