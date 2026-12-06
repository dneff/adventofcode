"""
Advent of Code 2026 - Day 6: Obscured Airfield
https://adventofcode.com/2026/day/6

The airfield's lighting system is a large, square grid of lights. Each light is connected to its
orthogonally (not diagonally) adjacent lights by wires. The puzzle input is the instruction manual:
each line is a light ID, a dash, and a comma-separated list of other light IDs it connects to.
"5-7,6,2" means light 5 connects to lights 7, 6 and 2. It says nothing about how 7, 6 and 2 connect
to each other. Connections aren't directional, so "1-2" and "2-1" describe the same wire.

Example manual and the grid it describes, whose middle light is 6:
    7-8                 4--9--2
    6-9,8               |  |  |
    1-4,6               1--6--5
    5-7,6,2             |  |  |
    9-2,4               3--8--7
    3-1
    8-3

Part 1: Analyze the wire connections described in the instruction manual.
What is the ID of the light which is exactly in the middle of the grid?

SOLUTION METHOD:
The corners of the grid are the only lights connected to exactly two others. A breadth-first
search from each corner gives every light's wire distance to that corner. The middle light is the
only one the same number of wires away from all four corners.
"""

import os
import sys
from collections import deque

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(SCRIPT_DIR, "../../"))

from aoc_helpers import AoCInput, AoCUtils  # noqa: E402

INPUT_FILE = AoCInput.input_path(__file__)


def parse_instruction_manual(lines):
    """Map each light ID to the set of light IDs it is connected to by a wire.

    Connections aren't directional, so every wire is recorded at both of its lights.
    """
    connections = {}
    for line in lines:
        light_id, connected_ids = line.split("-")
        for connected_id in connected_ids.split(","):
            connections.setdefault(light_id, set()).add(connected_id)
            connections.setdefault(connected_id, set()).add(light_id)
    return connections


def wire_distances_from(light_id, connections):
    """Map every light ID to the fewest wires between it and light_id (breadth-first search)."""
    distances = {light_id: 0}
    queue = deque([light_id])
    while queue:
        current_id = queue.popleft()
        for connected_id in connections[current_id]:
            if connected_id not in distances:
                distances[connected_id] = distances[current_id] + 1
                queue.append(connected_id)
    return distances


def corner_lights(connections):
    """The four corners of the grid: the only lights connected to exactly two others."""
    return [light_id for light_id, connected_ids in connections.items() if len(connected_ids) == 2]


def middle_light(connections):
    """ID of the light exactly in the middle of the grid.

    The middle light is the only one the same number of wires away from all four corners.
    """
    distances_from_corners = [wire_distances_from(corner, connections) for corner in corner_lights(connections)]
    for light_id in connections:
        if len({distances[light_id] for distances in distances_from_corners}) == 1:
            return light_id
    raise ValueError("No light is equally far from all four corners")


def solve():
    """ID of the light exactly in the middle of the grid."""
    connections = parse_instruction_manual(AoCInput.read_lines(INPUT_FILE))
    return middle_light(connections)


if __name__ == "__main__":
    AoCUtils.print_solution(AoCUtils.part_number(__file__), solve())
