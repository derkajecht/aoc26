#!/usr/bin/env python3

from collections import defaultdict

with open("input.txt", "r", encoding="UTF-8") as file:
    data = file.read()
    data = data.strip().split("\n")


def p1():
    squares = 0
    coords = []
    cols_to_rows = defaultdict(list)

    # get coords for all trees
    for r_idx, row in enumerate(data):
        for c_idx, value in enumerate(row):
            if value == "#":
                coords.append((r_idx, c_idx))
                cols_to_rows[c_idx].append(r_idx)

    coord_set = set(coords)

    # iterate through coords list, calculate distance between each tree
    # then see if a tree at found[row+distance][col] exists at each corner
    # if yes, square is found, increment sq_count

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

    return squares


print(p1())
