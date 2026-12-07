#!/usr/bin/env python3
from pathlib import Path
from collections import deque

raw = Path(__file__).with_name("input.txt").read_text(encoding="utf-8").strip()
lines = raw.splitlines()

# print(lines)


def map_known_coords():
    known_coords = {}
    queue = deque(lines)
    while queue and "SHOVEL" not in known_coords:
        current = queue.popleft()
        tokens = current.split()
        coord = tokens[0]
        # lines containing "at" can be directly added to the map
        if tokens[2] == "at":
            x, y = tokens[-1].split(",")
            known_coords[coord] = int(x), int(y)
        elif tokens[3] == "from" and tokens[-1] in known_coords:
            # coords to be added to coord's coords
            other_coord_coords = known_coords[tokens[-1]]
            x, y = tokens[2].split(",")
            known_coords[coord] = int(other_coord_coords[0]) + int(x), int(
                other_coord_coords[1]
            ) + int(y)
        elif (
            tokens[2] == "between"
            and tokens[3] in known_coords
            and tokens[5] in known_coords
        ):
            this_coords = known_coords[tokens[3]]
            that_coords = known_coords[tokens[5]]
            # formula to find x, y is this_coords[x/y] + that_coords[x/y] // 2
            x = (int(this_coords[0]) + (that_coords[0])) // 2
            y = (int(this_coords[1]) + (that_coords[1])) // 2
            known_coords[coord] = x, y
        else:
            queue.append(current)
    return known_coords


def p1():
    # get the known coords and add them to the dict
    known_coords = map_known_coords()
    print(known_coords["SHOVEL"])

    # part 1 = 17193,13857


def p2():
    pass


print("Part 1:", p1())
print("Part 2:", p2())
