#!/usr/bin/env python3
from collections import deque
from pathlib import Path
import math

raw = Path(__file__).with_name("input.txt").read_text(encoding="utf-8").strip()
lines = raw.splitlines()


def p1():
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

    # get grid side size
    side = math.isqrt(len(light_map))

    # iterate through the dict to find ID's with only 2 connections (corners)
    # store corners in a list to iterate through
    corners = []
    for id in light_map:
        length_dict = {key: len(value) for key, value in light_map.items()}
        length_key = length_dict[id]
        if length_key < 3:
            corners.append(id)

    # iterate through the grid, starting from each corner
    # step
    target_steps = (side // 2) * 2
    i = 0
    result = []
    for corner in corners:
        visited = {corner}
        queue = deque([corner])
        for _ in range(target_steps):
            wave_size = len(queue)
            for i in range(0, wave_size):
                current = queue.popleft()
                for neighbour in light_map[current]:
                    if neighbour not in visited:
                        visited.add(neighbour)
                        queue.append(neighbour)
        result.append(visited)

    return set.intersection(*result)


def p2():
    pass


print("Part 1:", p1())
print("Part 2:", p2())
