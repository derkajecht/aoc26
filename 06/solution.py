#!/usr/bin/env python3
from collections import deque
from pathlib import Path
import math

raw = Path(__file__).with_name("input.txt").read_text(encoding="utf-8").strip()
lines = raw.splitlines()


def helper():
    light_map = {}
    # create dict of ID - linked lights (set)
    for line in lines:
        id, linked = line.split("-")
        linked = linked.split(",")
        # print(linked[0])
        for i in range(0, len(linked)):
            # add linked nodes to the map
            if linked[i] not in light_map:
                light_map[linked[i]] = set()
            light_map[linked[i]].add(id)

            # add id to the map with its linked nodes in a set
            if id not in light_map:
                light_map[id] = set()
            light_map[id].add(linked[i])

    # store corners in a list to iterate through
    corners = []
    for id in light_map:
        length_dict = {key: len(value) for key, value in light_map.items()}
        length_key = length_dict[id]
        if length_key < 3:
            corners.append(id)

    # get grid side size
    side = math.isqrt(len(light_map))

    return light_map, corners, side


def rotate_90(grid):
    return [list(row) for row in zip(*grid[::-1])]


def p1():
    light_map, corners, side = helper()

    # iterate through the grid, starting from each corner
    # step
    target_steps = (side // 2) * 2
    result = []
    for corner in corners:
        visited = {corner}
        queue = deque([corner])
        for _ in range(target_steps):
            wave_size = len(queue)
            for _ in range(0, wave_size):
                current = queue.popleft()
                for neighbour in light_map[current]:
                    if neighbour not in visited:
                        visited.add(neighbour)
                        queue.append(neighbour)
        result.append(visited)

    return set.intersection(*result)


def p2():
    light_map, corners, side = helper()

    placed = {0}
    row_0 = []

    # seed the corner and its first neighbour
    start = corners[0]
    second = next(iter(light_map[start]))
    row_0.extend([start, second])
    placed.update([start, second])

    for _ in range(side - 2):
        prev = row_0[-1]
        for neighbour in light_map[prev]:
            if neighbour not in placed and len(light_map[neighbour]) <= 3:
                row_0.append(neighbour)
                placed.add(neighbour)
                break

    light_grid = [row_0]

    for _ in range(side - 1):
        prev_row = light_grid[-1]
        new_row = []

        for light in prev_row:
            for neighbour in light_map[light]:
                if neighbour not in placed:
                    new_row.append(neighbour)
                    placed.add(neighbour)
                    break

        light_grid.append(new_row)

    orientations = []
    # 4 rotations
    curr = light_grid
    for _ in range(4):
        orientations.append(curr)
        curr = rotate_90(curr)

        # 4 flipped rotations
    curr = light_grid[::-1]
    for _ in range(4):
        orientations.append(curr)
        curr = rotate_90(curr)

    target_1 = (47, 30)
    target_2 = (29, 59)
    target_3 = (56, 35)

    for candidate in orientations:
        pos = {
            val: (r, c) for r, row in enumerate(candidate) for c, val in enumerate(row)
        }
        r1, c1 = pos["1"]
        r2, c2 = pos["2"]
        r3, c3 = pos["3"]

        shift_r = target_1[0] - r1
        shift_c = target_1[1] - c1

        if (r2 + shift_r, c2 + shift_c) == target_2 and (
            r3 + shift_r,
            c3 + shift_c,
        ) == target_3:
            r, c = pos["2026"]
            print(r + shift_r, c + shift_c)


print("Part 1:", p1())
print("Part 2:", p2())
