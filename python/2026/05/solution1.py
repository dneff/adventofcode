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

Example: buttons [9] [*9] [/2] [1->9] [oct] [bksp] reach 0, 1, 2, 4, 5, 8, 9, 11, 13, 36, 40,
49, 81, 89, 99, 119, 121, 143, 729, 819, 891, 999, for a sum of 4268.

Part 1: What is the sum of every number reachable in at most three button presses?
"""

import os
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(SCRIPT_DIR, "../../"))

from aoc_helpers import AoCInput, AoCUtils  # noqa: E402

INPUT_FILE = AoCInput.input_path(__file__)

INITIAL_VALUE = 0
MAX_PRESSES = 3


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
    """Displayed value after pressing a button, given by its label without brackets."""
    if button.isdigit():
        return append_digit(displayed_value, int(button))
    if button.startswith("*"):
        return multiply(displayed_value, int(button[1:]))
    if button.startswith("/"):
        return divide(displayed_value, int(button[1:]))
    if "->" in button:
        old_digit, new_digit = map(int, button.split("->"))
        return replace_digit(displayed_value, old_digit, new_digit)
    if button == "oct":
        return to_octal(displayed_value)
    if button == "bksp":
        return backspace(displayed_value)
    raise ValueError(f"Unknown button: [{button}]")


def parse_buttons(line):
    """Button labels from the puzzle input, without brackets: "[*9] [oct]" -> ["*9", "oct"]."""
    return [button.strip("[]") for button in line.split()]


def reachable_values(buttons, max_presses):
    """Every displayed value reachable from the initial value in at most `max_presses` presses."""
    reachable = {INITIAL_VALUE}
    for _ in range(max_presses):
        reachable |= {press(value, button) for value in reachable for button in buttons}
    return reachable


def solve():
    """Sum of every number reachable in at most three button presses."""
    buttons = parse_buttons(AoCInput.read_file(INPUT_FILE))
    return sum(reachable_values(buttons, MAX_PRESSES))


if __name__ == "__main__":
    AoCUtils.print_solution(AoCUtils.part_number(__file__), solve())
