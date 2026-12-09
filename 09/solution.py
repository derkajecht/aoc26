#!/usr/bin/env python3
from pathlib import Path

raw = Path(__file__).with_name("input.txt").read_text(encoding="utf-8").strip()
lines = raw.splitlines()

grid = [list(row) for row in lines]

# each pos has exactly two connections

# # = obstruction, cannot pass through this tile
# | = connects tiles above and below it
# - = connects tiles to its left and right
# F = (R) same_row, next_col + (D) next_row, same_col
# 7 = (L) same_row, prev_col + (D) next_row, same_col
# L = (U) prev_row, same_col + (R) same_row, next_col
# J = (U) prev_row, same_col + (L) same_row, prev_col


# if false, coord is off the map - assign "#". else leave it.
def validate_cell(x, y):
    if x < 0 or y < 0:
        return False
    elif x >= len(grid) or y >= len(grid[0]):
        return False
    else:
        return True


# quick func to get neighbour coords (LDUR)
def neighbour_coords(x, y):
    L = x, y - 1
    D = x + 1, y
    U = x - 1, y
    R = x, y + 1
    return L, D, U, R


def p1():
    shapes = {
        "|": {"u", "d"},
        "-": {"l", "r"},
        "F": {"d", "r"},
        "7": {"d", "l"},
        "L": {"u", "r"},
        "J": {"u", "l"},
    }

    opposites = {
        "u": "d",
        "d": "u",
        "l": "r",
        "r": "l",
    }

    time = {
        "|": 2,
        "-": 3,
        "F": 5,
        "7": 7,
        "L": 11,
        "J": 13,
    }

    changed = True
    while changed:
        changed = False
        for i in range(0, len(grid)):
            for j in range(len(grid[i])):

                # go through each char at each position on each line.
                # check it's neighbours at L,D,U,R, if valid add those positions to a neighbours list per char (dict containing x,y)
                # if all neighbours are ".", skip to next char
                # perform logic on those neighbours to eliminate possible chars that can be added at the cur_pos;
                # J in U neighbour would eliminate - J, L & | from being inserted into the cur_pos
                # J in L neighbour would eliminate - J, 7 & - from being inserted into the cur_pos
                # # in D neighbour would eliminate - |, 7, F from being inserted into cur_pos

                # skip over cells that don't contain "."
                if grid[i][j] != ".":
                    continue

                # neighbours dict holds ldur neighbours for cur_pos within the grid
                neighbours = {
                    direction: grid[nx][ny] if validate_cell(nx, ny) else "#"
                    for direction, (nx, ny) in zip(
                        ("l", "d", "u", "r"), neighbour_coords(i, j)
                    )
                }

                candidates = set(shapes.keys())

                for direction, neighbour_char in neighbours.items():
                    if neighbour_char == ".":
                        continue
                    if neighbour_char == "#":
                        candidates = {
                            c for c in candidates if direction not in shapes[c]
                        }
                    if neighbour_char in shapes:
                        connects = opposites[direction] in shapes[neighbour_char]
                        candidates = {
                            c
                            for c in candidates
                            if (direction in shapes[c]) == connects
                        }
                if len(candidates) == 1:
                    grid[i][j] = candidates.pop()
                    changed = True

    # char_time
    # | takes 2 microseconds to print.
    # - takes 3 microseconds to print.
    # F takes 5 microseconds to print.
    # 7 takes 7 microseconds to print.
    # L takes 11 microseconds to print.
    # J takes 13 microseconds to print.

    # tile_pos = index of cur_char across whole grid
    # row_pos = row * 100
    # formula = char_time + (char_time * r_idx) + (char_time * 1000 * c_idx)
    # total += formula
    total = 0
    for r_idx, row in enumerate(grid):
        for c_idx, value in enumerate(row):
            if value == "." or value == "#":
                continue
            char_time = time[value]
            total += char_time + (char_time * r_idx) + (char_time * 1000 * c_idx)

    # part 1 = 7900614718
    return total


def p2():
    pass


print("Part 1:", p1())
print("Part 2:", p2())
