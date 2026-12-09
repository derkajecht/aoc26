#!/usr/bin/env python3
from pathlib import Path
from collections import deque
import sys

sys.setrecursionlimit(10000)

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

time = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}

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


def get_candidates(g, r, c):
    possible = set(shapes.keys())
    for direction, (nx, ny) in zip(("l", "d", "u", "r"), neighbour_coords(r, c)):
        neighbour_char = g[nx][ny] if validate_cell(nx, ny) else "#"
        if neighbour_char == ".":
            continue
        if neighbour_char == "#":
            possible = {ch for ch in possible if direction not in shapes[ch]}
        elif neighbour_char in shapes:
            connects = opposites[direction] in shapes[neighbour_char]
            possible = {ch for ch in possible if (direction in shapes[ch]) == connects}
    return possible


# walk connected traces from (start_r, start_c) to see if a smaller closed loop formed
def closes_premature_loop(grid, start_r, start_c, total_traces):
    prev = None
    curr = (start_r, start_c)
    visited = 0

    while True:
        visited += 1
        r, c = curr
        shape = grid[r][c]
        dir_map = dict(zip(("l", "d", "u", "r"), neighbour_coords(r, c)))

        # follow the connection that doesn't step backwards
        next_cell = None
        for direction in shapes[shape]:
            nr, nc = dir_map[direction]
            if (nr, nc) != prev:
                next_cell = (nr, nc)
                break

        nr, nc = next_cell
        # if path hits an unsolved "." cell, the loop is still open
        if not validate_cell(nr, nc) or grid[nr][nc] == "." or grid[nr][nc] == "#":
            return False

        # if we looped back to start, only valid if every trace tile was visited
        if (nr, nc) == (start_r, start_c):
            return visited < total_traces

        prev = curr
        curr = (nr, nc)


def propagate(grid, coords, total_traces):
    queue = deque()
    for r, c in coords:
        if closes_premature_loop(grid, r, c, total_traces):
            return None
        for nr, nc in neighbour_coords(r, c):
            if validate_cell(nr, nc) and grid[nr][nc] == ".":
                queue.append((nr, nc))

    while queue:
        r, c = queue.popleft()
        if grid[r][c] != ".":
            continue

        opts = get_candidates(grid, r, c)
        if len(opts) == 0:
            return None

        if len(opts) == 1:
            grid[r][c] = opts.pop()
            if closes_premature_loop(grid, r, c, total_traces):
                return None
            for nr, nc in neighbour_coords(r, c):
                if validate_cell(nr, nc) and grid[nr][nc] == ".":
                    queue.append((nr, nc))
    return True


def solve_grid(grid, total_traces):
    best_cell = None
    best_opts = None

    # find candidate with fewest valid candidates
    for r_idx, row in enumerate(grid):
        for c_idx, value in enumerate(row):
            if grid[r_idx][c_idx] == ".":
                opts = get_candidates(grid, r_idx, c_idx)
                if len(opts) == 0:
                    return None
                if best_opts is None or len(opts) < len(best_opts):
                    best_cell = (r_idx, c_idx)
                    best_opts = opts

    # base case - no "." cells found, confirm all traces form one single loop
    if best_cell is None:
        for r_idx, row in enumerate(grid):
            for c_idx, value in enumerate(row):
                if value != "#":
                    if closes_premature_loop(grid, r_idx, c_idx, total_traces):
                        return None
                    return grid
        return grid

    r, c = best_cell
    for choice in best_opts:
        new_grid = [row[:] for row in grid]
        new_grid[r][c] = choice

        # caused by contradiction or premature sub-loop, try next choice
        if not propagate(new_grid, [(r, c)], total_traces):
            continue

        result = solve_grid(new_grid, total_traces)
        if result is not None:
            return result

    return None


def populate_grid(grid):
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

    return grid


def p1():
    new_grid = populate_grid([row[:] for row in grid])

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
    for r_idx, row in enumerate(new_grid):
        for c_idx, value in enumerate(row):
            if value == "." or value == "#":
                continue
            char_time = time[value]
            total += char_time + (char_time * r_idx) + (char_time * 1000 * c_idx)

    # part 1 = 7900614718
    return total


def p2():
    # run part 1 deduction first and count total non-obstruction trace tiles
    start_grid = populate_grid([row[:] for row in grid])
    total_traces = sum(1 for row in start_grid for value in row if value != "#")

    new_grid = solve_grid(start_grid, total_traces)
    total = 0
    for r_idx, row in enumerate(new_grid):
        for c_idx, value in enumerate(row):
            if value == "#":
                continue
            char_time = time[value]
            total += char_time + (char_time * r_idx) + (char_time * 1000 * c_idx)

    # part 2 = 8724107804
    return total


print("Part 1:", p1())
print("Part 2:", p2())
