"""
Advent of Code 2026 - Day 5: Rhythmic Factory
https://adventofcode.com/2026/day/5

A fancy microwave's screen initially displays the value 0. Its buttons change the displayed value:
    [A]     appends digit A to the displayed value (a displayed 0 is replaced by A)
    [*A]    multiplies the displayed value by A
    [/A]    divides the displayed value by A, rounded down
    [A->B]  replaces all instances of digit A in the displayed value with B
    [oct]   replaces the displayed value with the digits of its octal representation
    [bksp]  removes the rightmost digit of the displayed value (a single digit becomes 0)
The puzzle input is the available buttons, on one line separated by spaces.
Each distinct reachable value is counted once, including 0 (no buttons pressed).

The fancy microwave's screen can only display at most four digits. As a safety feature, if a button
would cause the value displayed by the screen to exceed four digits, that button instead does nothing.

Part 2: What is the sum of every number reachable in any number of button presses?
"""

import os
import sys
from collections import deque

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(SCRIPT_DIR, "../../"))

from aoc_helpers import AoCInput, AoCUtils  # noqa: E402

INPUT_FILE = AoCInput.input_path(__file__)

INITIAL_VALUE = 0
MAX_DISPLAYED_VALUE = 9999  # the screen can display at most four digits


def append_digit(displayed_value, digit):
    """[A]: append the digit; a displayed 0 is replaced by it."""
    if displayed_value == 0:
        return digit
    return displayed_value * 10 + digit


def multiply(displayed_value, factor):
    """[*A]: multiply the displayed value by A."""
    return displayed_value * factor


def divide(displayed_value, divisor):
    """[/A]: divide the displayed value by A, rounded down."""
    return displayed_value // divisor


def replace_digit(displayed_value, old_digit, new_digit):
    """[A->B]: replace all instances of digit A with digit B."""
    return int(str(displayed_value).replace(str(old_digit), str(new_digit)))


def to_octal(displayed_value):
    """[oct]: replace the displayed value with the digits of its octal representation."""
    return int(oct(displayed_value).removeprefix("0o"))


def backspace(displayed_value):
    """[bksp]: remove the rightmost digit; a single remaining digit becomes 0."""
    return displayed_value // 10


def press(displayed_value, button):
    """Displayed value after pressing a button, given by its label without brackets.

    A press that would exceed four digits does nothing, leaving the displayed value unchanged.
    """
    if button.isdigit():
        new_value = append_digit(displayed_value, int(button))
    elif button.startswith("*"):
        new_value = multiply(displayed_value, int(button[1:]))
    elif button.startswith("/"):
        new_value = divide(displayed_value, int(button[1:]))
    elif "->" in button:
        old_digit, new_digit = map(int, button.split("->"))
        new_value = replace_digit(displayed_value, old_digit, new_digit)
    elif button == "oct":
        new_value = to_octal(displayed_value)
    elif button == "bksp":
        new_value = backspace(displayed_value)
    else:
        raise ValueError(f"Unknown button: [{button}]")
    return new_value if new_value <= MAX_DISPLAYED_VALUE else displayed_value


def parse_buttons(line):
    """Button labels from the puzzle input, without brackets: "[*9] [oct]" -> ["*9", "oct"]."""
    return [button.strip("[]") for button in line.split()]


def reachable_values(buttons):
    """Every displayed value reachable from the initial value in any number of presses.

    A button's effect depends only on the displayed value, so each value needs exploring once.
    The four-digit screen limits that to at most 10,000 values, and the search ends when none
    are left unexplored.
    """
    reachable = {INITIAL_VALUE}
    unexplored = deque([INITIAL_VALUE])
    while unexplored:
        displayed_value = unexplored.popleft()
        for button in buttons:
            new_value = press(displayed_value, button)
            if new_value not in reachable:
                reachable.add(new_value)
                unexplored.append(new_value)
    return reachable


def solve():
    """Sum of every number reachable in any number of button presses."""
    buttons = parse_buttons(AoCInput.read_file(INPUT_FILE))
    return sum(reachable_values(buttons))


if __name__ == "__main__":
    AoCUtils.print_solution(AoCUtils.part_number(__file__), solve())
