"""
Advent of Code 2026 - Day 4: Perilous Pier
https://adventofcode.com/2026/day/4

Each input line is a barcode: an ordered list of colors, red (r), orange (o), yellow (y),
green (g), blue (b) and violet (v). An illegible color is shown as a question mark (?) and
may be any color. The printer takes a list of instructions, one color each, and repeats that
list until the barcode reaches its length. Extra output past the end of the barcode is discarded.
The printer charges per instruction, and nothing carries over between barcodes.

Example: "rgbrgbrgbr" -> 3, "?rv" -> 2, "o??v???y" -> 5, "??bg?v??" -> 4, "??b?????" -> 1,
"???" -> 1, for a total of 16.

Part 1: Figure out the fewest number of instructions required to
reprint each barcode in the list. What is the total number of required instructions?
"""

import os
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(SCRIPT_DIR, "../../"))

from aoc_helpers import AoCInput, AoCUtils  # noqa: E402

INPUT_FILE = os.path.join(SCRIPT_DIR, "../../../../aoc-data/2026/4/input")

ILLEGIBLE = "?"


def colors_printed_by(barcode, instruction, instruction_count):
    """Legible colors in the barcode that this instruction prints, as the list repeats.

    With `instruction_count` instructions, instruction k prints barcode positions
    k, k + instruction_count, k + 2 * instruction_count, and so on.
    """
    positions = range(instruction, len(barcode), instruction_count)
    return {barcode[pos] for pos in positions} - {ILLEGIBLE}


def can_reprint(barcode, instruction_count):
    """True if some list of `instruction_count` instructions reprints the barcode.

    Each instruction prints one color, so the legible colors it covers must all match.
    An instruction that covers only illegible colors can be any color.
    """
    return all(
        len(colors_printed_by(barcode, instruction, instruction_count)) <= 1
        for instruction in range(instruction_count)
    )


def fewest_instructions(barcode):
    """Fewest instructions needed to reprint the barcode.

    One instruction per barcode position always works, so the search always finds an answer.
    """
    return next(count for count in range(1, len(barcode) + 1) if can_reprint(barcode, count))


def solve_part1():
    """Total number of instructions required to reprint every barcode."""
    barcodes = AoCInput.read_lines(INPUT_FILE)
    return sum(fewest_instructions(barcode) for barcode in barcodes)


if __name__ == "__main__":
    AoCUtils.print_solution(1, solve_part1())
