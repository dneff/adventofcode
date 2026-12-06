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

The lighting system also comes with a method to set up the grid in exactly the correct
orientation, by putting the lights with IDs 1, 2 and 3 at specific coordinates:
    The light with ID 1 goes at coordinates 47,30.
    The light with ID 2 goes at coordinates 29,59.
    The light with ID 3 goes at coordinates 56,35.

Part 2: Once the lighting system is correctly positioned, what are the coordinates of the light
with ID 2026?

SOLUTION METHOD:
In a complete grid wired orthogonally, the fewest wires between two lights equals the Manhattan
distance between their coordinates. A breadth-first search from a positioned light gives every
light's wire distance to it, so each light must lie on a diamond of coordinates at that distance
around the positioned light. Intersecting the diamonds around every positioned light narrows a
light's possible coordinates. When only one remains, that light is positioned and becomes another
reference for the rest. Passes over the grid repeat until light 2026 is positioned.
"""

import os
import sys
from collections import deque

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(SCRIPT_DIR, "../../"))

from aoc_helpers import AoCInput, AoCUtils  # noqa: E402

INPUT_FILE = AoCInput.input_path(__file__)

GIVEN_COORDINATES = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}
TARGET_LIGHT = "2026"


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
    """Map every light ID to the fewest wires between it and light_id (breadth-first search).

    In a complete grid wired orthogonally, this equals the Manhattan distance between the lights.
    """
    distances = {light_id: 0}
    queue = deque([light_id])
    while queue:
        current_id = queue.popleft()
        for connected_id in connections[current_id]:
            if connected_id not in distances:
                distances[connected_id] = distances[current_id] + 1
                queue.append(connected_id)
    return distances


def coordinates_at_distance(center, distance):
    """Every coordinate exactly `distance` steps from center in Manhattan distance.

    These form a diamond around center: 1 coordinate at distance 0, otherwise 4 * distance.
    """
    x0, y0 = center
    coordinates = []
    for dx in range(-distance, distance + 1):
        dy = distance - abs(dx)
        coordinates.append((x0 + dx, y0 + dy))
        if dy != 0:
            coordinates.append((x0 + dx, y0 - dy))
    return coordinates


def possible_coordinates(light_id, positioned, distances_from):
    """Coordinates consistent with light_id's wire distance to every positioned light.

    Each positioned light limits light_id to a diamond around it, so intersect the diamonds.
    """
    diamonds = (
        set(coordinates_at_distance(coordinates, distances_from[positioned_id][light_id]))
        for positioned_id, coordinates in positioned.items()
    )
    candidates = next(diamonds)
    for diamond in diamonds:
        candidates &= diamond
        if len(candidates) <= 1:
            break
    return candidates


def position_light(target_id, connections, given_coordinates):
    """Coordinates of target_id once the grid is correctly positioned.

    Starting from the given coordinates, position every light whose possible coordinates narrow
    to one. Each newly positioned light constrains the rest, so passes repeat until the target is
    positioned; a pass that positions nothing new raises instead of looping forever.
    """
    positioned = dict(given_coordinates)
    distances_from = {light_id: wire_distances_from(light_id, connections) for light_id in positioned}
    while target_id not in positioned:
        positioned_new_light = False
        for light_id in connections:
            if light_id in positioned:
                continue
            candidates = possible_coordinates(light_id, positioned, distances_from)
            if len(candidates) == 1:
                positioned[light_id] = candidates.pop()
                distances_from[light_id] = wire_distances_from(light_id, connections)
                positioned_new_light = True
        if not positioned_new_light:
            raise ValueError(f"Could not position light {target_id}")
    return positioned[target_id]


def solve():
    """Coordinates of the light with ID 2026, as "x,y"."""
    connections = parse_instruction_manual(AoCInput.read_lines(INPUT_FILE))
    x, y = position_light(TARGET_LIGHT, connections, GIVEN_COORDINATES)
    return f"{x},{y}"


if __name__ == "__main__":
    AoCUtils.print_solution(AoCUtils.part_number(__file__), solve())
