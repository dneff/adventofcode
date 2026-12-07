"""
Advent of Code 2026 - Day 7: Lava Flows
https://adventofcode.com/2026/day/7

The Elves forgot the shovel needed to dig out a barrel buried at the base of a volcano. An
emergency backup shovel is nearby, and its position is given by the location instructions (the
puzzle input). The instructions describe a set of 2D locations, each named by a unique sequence of
capital letters, in three ways:

    X is at 123,456        location X is at coordinates 123,456
    Y is -2,+8 from X      location Y is found by starting at location X and going -2,+8 from there
    Z is between X and Y   location Z is exactly halfway between locations X and Y

Instructions may refer to locations described later in the input, and the Elf warns that there are
a lot of extra unrelated instructions in there for non-shovel things.

Part 1: What are the coordinates of the SHOVEL?

SOLUTION METHOD:
Keep a queue of instructions and a table of known coordinates. An instruction whose referenced
locations are all known places its location and is dropped; one that refers to a location not yet
known goes to the back of the queue to be tried again later. Every instruction on the chain under
SHOVEL eventually resolves, so the loop stops as soon as SHOVEL has coordinates. The unrelated
instructions, some of which refer to locations that are never described at all, are simply never
needed.
"""

import os
import sys
from collections import deque

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(SCRIPT_DIR, "../../"))

from aoc_helpers import AoCInput, AoCUtils  # noqa: E402

INPUT_FILE = AoCInput.input_path(__file__)
TARGET = "SHOVEL"

Coordinates = tuple[int, int]


def parse_coordinates(text: str) -> Coordinates:
    """'123,456' -> (123, 456). Also reads offsets like '-2,+8'."""
    x, y = (int(part) for part in text.split(","))
    return (x, y)


def add(p: Coordinates, q: Coordinates) -> Coordinates:
    return (p[0] + q[0], p[1] + q[1])


def halfway_between(p: Coordinates, q: Coordinates) -> Coordinates:
    return ((p[0] + q[0]) // 2, (p[1] + q[1]) // 2)


def place_location(instruction: str, coordinates: dict[str, Coordinates]) -> bool:
    """Work out the coordinates of the location an instruction describes.

    Returns True if the location was placed (or needed nothing), and False if the
    instruction refers to a location whose coordinates are not known yet.
    """
    words = instruction.split()
    location = words[0]

    if " is at " in instruction:
        # 'X is at 123,456'
        coordinates[location] = parse_coordinates(words[-1])
        return True

    if " from " in instruction:
        # 'Y is -2,+8 from X'
        offset, origin = parse_coordinates(words[2]), words[-1]
        if origin not in coordinates:
            return False
        coordinates[location] = add(coordinates[origin], offset)
        return True

    if " is between " in instruction:
        # 'Z is between X and Y'
        end_a, end_b = words[-3], words[-1]
        if end_a not in coordinates or end_b not in coordinates:
            return False
        coordinates[location] = halfway_between(coordinates[end_a], coordinates[end_b])
        return True

    raise ValueError(f"unrecognised instruction: {instruction!r}")


def solve():
    """Answer the puzzle question for this part."""
    instructions = deque(AoCInput.read_lines(INPUT_FILE))
    coordinates: dict[str, Coordinates] = {}

    # Each pass tries every instruction that is still waiting on another location.
    while instructions:
        waiting = len(instructions)
        for _ in range(waiting):
            instruction = instructions.popleft()
            if not place_location(instruction, coordinates):
                instructions.append(instruction)
            if TARGET in coordinates:
                x, y = coordinates[TARGET]
                return f"{x},{y}"
        if len(instructions) == waiting:
            raise RuntimeError(f"{TARGET} not found; {waiting} instructions can never be resolved")


if __name__ == "__main__":
    AoCUtils.print_solution(AoCUtils.part_number(__file__), solve())
