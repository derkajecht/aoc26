#!/usr/bin/env python3
from pathlib import Path
from collections import deque
import math

raw = Path(__file__).with_name("input.txt").read_text(encoding="utf-8").strip()
lines = raw.splitlines()

grid = [list(line) for line in lines]
rows, cols = len(grid), len(grid[0])


def parse_sections(text):
    # split input into separate sections on blank lines
    sections = []
    current = []
    for line in text.splitlines():
        if line.strip():
            current.append(list(line))
        elif current:
            sections.append(current)
            current = []
    if current:
        sections.append(current)
    return sections


def p1():
    sections = parse_sections(raw)
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    # store section counts per robot
    section_counts = []

    for _, grid in enumerate(sections):
        rows, cols = len(grid), len(grid[0])

        robots = [
            (r_idx, c_idx)
            for r_idx, row in enumerate(grid)
            for c_idx, value in enumerate(row)
            if value == "@"
        ]

        step_count = []

        for rr, rc in robots:
            queue = deque([(rr, rc, 0)])
            visited = {(rr, rc)}
            found = {}
            step_total = 0

            while queue:
                qr, qc, dist = queue.popleft()

                if grid[qr][qc] == "S":
                    found[(qr, qc)] = dist
                    step_total += dist

                for dr, dc in directions:
                    nr, nc = qr + dr, qc + dc
                    if 0 <= nr < rows and 0 <= nc < cols:
                        if (nr, nc) not in visited and grid[nr][nc] in (".", "S"):
                            visited.add((nr, nc))
                            queue.append((nr, nc, dist + 1))
            step_count.append(step_total)
            print(step_total)
        section_counts.append(step_count)

    # get sum of each section and multiply the values together
    section_result = []
    for section in section_counts:
        section_result.append(sum(section))

    return math.prod(section_result)


def p2():
    pass


print("Part 1:", p1())
print("Part 2:", p2())
