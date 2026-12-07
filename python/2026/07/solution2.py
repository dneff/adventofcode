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

Part 2: What are the coordinates of X?

X cannot be placed the way SHOVEL was. Following its instructions downward ends at locations that
no instruction ever describes. Many locations, however, are described by more than one instruction,
and each extra description is another equation.

SOLUTION METHOD:
Read every instruction as a linear equation between the locations it names rather than as a
one-way recipe for the location on the left:

    X is at 123,456          X             = (123, 456)
    Y is -2,+8 from X        Y - X         = (-2, 8)
    Z is between X and Y     Z - X/2 - Y/2 = (0, 0)

Locations that no instruction describes become free variables, and every set of coordinates is
stored symbolically: a constant plus a weighted sum of free variables. With the free variables in
place, every instruction has at most one unknown location and can be solved for it directly. When
an instruction comes up whose locations are all already known, it is a constraint: the difference
between its two sides must be zero. If that difference still mentions a free variable, solve for
that variable and substitute the result everywhere, eliminating it. X is placed once no free
variable remains in its coordinates.
"""

import os
import sys
from collections import deque
from dataclasses import dataclass, field
from fractions import Fraction

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(SCRIPT_DIR, "../../"))

from aoc_helpers import AoCInput, AoCUtils  # noqa: E402

INPUT_FILE = AoCInput.input_path(__file__)
TARGET = "X"

ONE = Fraction(1)
HALF = Fraction(1, 2)


@dataclass
class Coordinates:
    """A location's coordinates as a constant plus a weighted sum of free variables.

    Each weight applies to both axes; only the constant differs between x and y.
    The coordinates are fully known when ``variables`` is empty.
    """
    constant: tuple[Fraction, Fraction] = (Fraction(0), Fraction(0))
    variables: dict[str, Fraction] = field(default_factory=dict)

    @staticmethod
    def at(x: int, y: int) -> "Coordinates":
        return Coordinates((Fraction(x), Fraction(y)))

    @staticmethod
    def free_variable(name: str) -> "Coordinates":
        return Coordinates(variables={name: ONE})

    @property
    def is_known(self) -> bool:
        return not self.variables

    def scale(self, k: Fraction) -> "Coordinates":
        return Coordinates(
            (self.constant[0] * k, self.constant[1] * k),
            {name: weight * k for name, weight in self.variables.items()},
        )

    def __add__(self, other: "Coordinates") -> "Coordinates":
        variables = dict(self.variables)
        for name, weight in other.variables.items():
            variables[name] = variables.get(name, Fraction(0)) + weight
        return Coordinates(
            (self.constant[0] + other.constant[0], self.constant[1] + other.constant[1]),
            {name: weight for name, weight in variables.items() if weight != 0},
        )

    def __sub__(self, other: "Coordinates") -> "Coordinates":
        return self + other.scale(-ONE)

    def substitute(self, name: str, replacement: "Coordinates") -> "Coordinates":
        """Replace every occurrence of free variable ``name`` with ``replacement``."""
        if name not in self.variables:
            return self
        weight = self.variables[name]
        without = Coordinates(self.constant, {v: w for v, w in self.variables.items() if v != name})
        return without + replacement.scale(weight)

    def __str__(self) -> str:
        assert self.is_known, f"not fully known: {self!r}"
        x, y = self.constant
        assert x.denominator == 1 and y.denominator == 1, f"not on the integer grid: {self!r}"
        return f"{x},{y}"


Equation = tuple[list[str], list[Fraction], Coordinates]


def parse_coordinates(text: str) -> Coordinates:
    """'123,456' -> known coordinates (123, 456). Also reads offsets like '-2,+8'."""
    x, y = (int(part) for part in text.split(","))
    return Coordinates.at(x, y)


def parse_instruction(instruction: str) -> Equation:
    """Read an instruction as the linear equation  sum(weight * location) = constant.

    Returns (locations, weights, constant):
        'X is at 123,456'         ->  [X],       [1],           (123, 456)
        'Y is -2,+8 from X'       ->  [Y, X],    [1, -1],       (-2, 8)
        'Z is between X and Y'    ->  [Z, X, Y], [1, -1/2, -1/2], (0, 0)
    """
    words = instruction.split()
    if " is at " in instruction:
        return [words[0]], [ONE], parse_coordinates(words[-1])
    if " from " in instruction:
        return [words[0], words[-1]], [ONE, -ONE], parse_coordinates(words[2])
    if " is between " in instruction:
        return [words[0], words[-3], words[-1]], [ONE, -HALF, -HALF], Coordinates()
    raise ValueError(f"unrecognised instruction: {instruction!r}")


def weighted_sum(equation: Equation, known: dict[str, Coordinates], skip: str | None = None) -> Coordinates:
    """Sum the weighted locations on the left of an equation, optionally leaving one out."""
    locations, weights, _ = equation
    total = Coordinates()
    for location, weight in zip(locations, weights):
        if location != skip:
            total = total + known[location].scale(weight)
    return total


def eliminate(residual: Coordinates, coordinates: dict[str, Coordinates]) -> None:
    """Given an expression that must equal zero, solve for one free variable and substitute it away."""
    name, weight = next(iter(residual.variables.items()))
    # residual = weight * name + rest = 0   ->   name = -rest / weight
    rest = Coordinates(residual.constant, {v: w for v, w in residual.variables.items() if v != name})
    replacement = rest.scale(-ONE / weight)
    for location in coordinates:
        coordinates[location] = coordinates[location].substitute(name, replacement)


def apply_instruction(instruction: str, coordinates: dict[str, Coordinates]) -> bool:
    """Solve an instruction for its one unknown location, or use it as a constraint.

    Returns True once the instruction has been used and can be dropped from the queue,
    and False if it still names two or more unknown locations and must wait.
    """
    equation = parse_instruction(instruction)
    locations, weights, constant = equation
    unknown = [location for location in locations if location not in coordinates]

    if len(unknown) >= 2:
        return False

    if len(unknown) == 1:
        location = unknown[0]
        weight = weights[locations.index(location)]
        coordinates[location] = (constant - weighted_sum(equation, coordinates, skip=location)).scale(ONE / weight)
        return True

    # Every location is already known: the instruction is a constraint, not a placement.
    residual = weighted_sum(equation, coordinates) - constant
    if not residual.is_known:
        eliminate(residual, coordinates)
    elif residual.constant != (0, 0):
        raise ValueError(f"inconsistent instruction: {instruction!r} is off by {residual.constant}")
    return True


def solve():
    """Answer the puzzle question for this part."""
    instructions = deque(AoCInput.read_lines(INPUT_FILE))

    # Locations that no instruction describes become free variables.
    described = {parse_instruction(line)[0][0] for line in instructions}
    named = {location for line in instructions for location in parse_instruction(line)[0]}
    coordinates = {location: Coordinates.free_variable(location) for location in named - described}

    # Each pass tries every instruction that is still waiting on another location.
    while instructions:
        waiting = len(instructions)
        for _ in range(waiting):
            instruction = instructions.popleft()
            if not apply_instruction(instruction, coordinates):
                instructions.append(instruction)
        if len(instructions) == waiting:
            raise RuntimeError(f"{waiting} instructions can never be resolved")

    return str(coordinates[TARGET])


if __name__ == "__main__":
    AoCUtils.print_solution(AoCUtils.part_number(__file__), solve())
