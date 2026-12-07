#!/usr/bin/env python3
from pathlib import Path
from collections import deque
from fractions import Fraction

raw = Path(__file__).with_name("input.txt").read_text(encoding="utf-8").strip()
lines = raw.splitlines()


def map_known_coords():
    known_coords = {}
    all_names = set()
    for line in lines:
        tokens = line.split()
        all_names.add(tokens[0])
        if tokens[3] == "from":
            all_names.add(tokens[-1])
        elif tokens[2] == "between":
            all_names.update((tokens[3], tokens[5]))

    names = sorted(all_names)
    idx = {name: i for i, name in enumerate(names)}
    n = len(names)
    rows = []

    queue = deque(lines)
    # while queue and "SHOVEL" not in known_coords: # part 1 loop
    while queue:
        current = queue.popleft()
        tokens = current.split()
        coord = tokens[0]
        row = [Fraction(0)] * (n + 2)
        row[idx[coord]] = Fraction(1)

        # lines containing "at" can be directly added to the map
        if tokens[2] == "at":
            x, y = tokens[-1].split(",")
            known_coords[coord] = int(x), int(y)
            row[n] = Fraction(int(x))
            row[n + 1] = Fraction(int(y))
        elif tokens[3] == "from":
            # coords to be added to coord's coords
            x, y = tokens[2].split(",")
            row[idx[tokens[-1]]] = Fraction(-1)
            row[n] = Fraction(int(x))
            row[n + 1] = Fraction(int(y))
        elif tokens[2] == "between":
            # formula to find x, y is this_coords[x/y] + that_coords[x/y] // 2
            row[idx[tokens[3]]] = Fraction(-1, 2)
            row[idx[tokens[5]]] = Fraction(-1, 2)
        rows.append(row)

    pivot_row = 0
    for col in range(n):
        found = next(
            (r for r in range(pivot_row, len(rows)) if rows[r][col] != 0), None
        )
        if found is None:
            continue
        rows[pivot_row], rows[found] = rows[found], rows[pivot_row]
        piv = rows[pivot_row][col]
        rows[pivot_row] = [v / piv for v in rows[pivot_row]]

        for r in range(len(rows)):
            if r != pivot_row and rows[r][col] != 0:
                factor = rows[r][col]
                rows[r] = [rv - factor * pv for rv, pv in zip(rows[r], rows[pivot_row])]
        pivot_row += 1

    for row in rows:
        nonzero = [c for c in range(n) if row[c] != 0]
        if len(nonzero) == 1:
            c = nonzero[0]
            known_coords[names[c]] = int(row[n]), int(row[n + 1])

    return known_coords


def p1(known_coords):
    # part 1 = 17193,13857
    x, y = known_coords["SHOVEL"]
    return f"{x},{y}"


# not a scooby really on how to approach this one...
# gave my good friend gemmy a leaning on to solve this part.
# a good bit of learning was achieved though.
def p2(known_coords):
    # part 2 = 10066,19624
    x, y = known_coords["X"]
    return f"{x},{y}"


# get the known coords and add them to the dict
known_coords = map_known_coords()
print("Part 1:", p1(known_coords))
print("Part 2:", p2(known_coords))
