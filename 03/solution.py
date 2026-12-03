#!/usr/bin/env python3

from collections import defaultdict

with open("input.txt", "r", encoding="UTF-8") as file:
    data = file.read()
    data = data.strip().split("\n")


def helper():
    coords = []
    cols_to_rows = defaultdict(list)

    # get coords for all trees
    for r_idx, row in enumerate(data):
        for c_idx, value in enumerate(row):
            if value == "#":
                coords.append((r_idx, c_idx))
                cols_to_rows[c_idx].append(r_idx)

    coord_set = set(coords)

    return coords, coord_set, cols_to_rows


def p1():
    squares = 0
    _, coord_set, cols_to_rows = helper()

    # iterate through coords list, calculate distance between each tree
    # then see if a tree at each corner

    for col, rows in cols_to_rows.items():
        rows.sort()
        for i in range(len(rows) - 1):
            for j in range(i + 1, len(rows)):
                r1 = rows[i]
                r2 = rows[j]
                dist = r2 - r1

                if dist == 0:
                    continue

                if (r1, col + dist) in coord_set and (r2, col + dist) in coord_set:
                    squares += 1

    # Part 1 = 327
    return squares


def p2():
    coords, coord_set, _ = helper()

    n = len(coords)
    diag_matches = 0

    for i in range(n):
        r1, c1 = coords[i]
        for j in range(i + 1, n):
            r2, c2 = coords[j]

            dr = r2 - r1
            dc = c2 - c1

            if dr == 0 and dc == 0:
                continue

            # cant form diagonal on odd number coords
            if (dr + dc) % 2 != 0 or (dr - dc) % 2 != 0:
                continue

            # compute other two corners;
            # had to get help from LLM for the correct formula. got a bit stuck here
            r3 = (r1 + r2 - dc) // 2
            c3 = (c1 + c2 + dr) // 2

            r4 = (r1 + r2 + dc) // 2
            c4 = (c1 + c2 - dr) // 2

            if (r3, c3) in coord_set and (r4, c4) in coord_set:
                diag_matches += 1

    # part 2 - 1242
    return diag_matches // 2


# two star and the dream police


print(p1())
print(p2())
