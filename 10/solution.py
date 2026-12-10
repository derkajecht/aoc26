#!/usr/bin/env python3
from pathlib import Path
from collections import deque
import math
import heapq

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
            step_total = 0

            while queue:
                qr, qc, dist = queue.popleft()

                if grid[qr][qc] == "S":
                    step_total += dist

                for dr, dc in directions:
                    nr, nc = qr + dr, qc + dc
                    if 0 <= nr < rows and 0 <= nc < cols:
                        if (nr, nc) not in visited and grid[nr][nc] in (".", "S"):
                            visited.add((nr, nc))
                            queue.append((nr, nc, dist + 1))
            step_count.append(step_total)
        section_counts.append(step_count)

    # get sum of each section and multiply the values together
    section_result = []
    for section in section_counts:
        section_result.append(sum(section))

    # part 1 = 53528903680
    return math.prod(section_result)


def compute_dist_to_s(grid):
    # shortest steps from any cell to the nearest "S"
    rows, cols = len(grid), len(grid[0])
    dist = [[None] * cols for _ in range(rows)]
    queue = deque()

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "S":
                dist[r][c] = 0
                queue.append((r, c))

    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    while queue:
        r, c = queue.popleft()
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols:
                if grid[nr][nc] != "#" and dist[nr][nc] is None:
                    dist[nr][nc] = dist[r][c] + 1
                    queue.append((nr, nc))

    return dist


def heuristic(state, dist_to_s):
    costs = []
    for r, c in state:
        d = dist_to_s[r][c]
        if d is None:
            return None  # unreachable "S" for at least one robot
        costs.append(d)
    return max(costs) if costs else 0


def step_robots(grid, state, dr, dc):
    rows, cols = len(grid), len(grid[0])
    next_positions = []
    for r, c in state:
        nr, nc = r + dr, c + dc
        if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] != "#":
            next_positions.append((nr, nc))
        else:
            next_positions.append((r, c))
    return tuple(next_positions)


def p2():
    sections = parse_sections(raw)
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    section_counts = []

    for sec_idx, grid in enumerate(sections):
        start_state = tuple(
            (r_idx, c_idx)
            for r_idx, row in enumerate(grid)
            for c_idx, value in enumerate(row)
            if value == "@"
        )

        if not start_state or all(grid[r][c] == "S" for r, c in start_state):
            section_counts.append(0)
            continue

        dist_to_s = compute_dist_to_s(grid)
        h0 = heuristic(start_state, dist_to_s)
        if h0 is None:
            section_counts.append(None)
            continue

        # heap entries: (f_score, steps, state)
        heap = [(h0, 0, start_state)]
        best_steps = {start_state: 0}
        min_steps = None

        while heap:
            _, steps, state = heapq.heappop(heap)

            if min_steps is not None and steps >= min_steps:
                break

            if steps > best_steps.get(state, steps):
                continue

            for dr, dc in directions:
                next_state = step_robots(grid, state, dr, dc)
                new_steps = steps + 1

                if all(grid[r][c] == "S" for r, c in next_state):
                    if min_steps is None or new_steps < min_steps:
                        min_steps = new_steps
                    continue

                if new_steps >= best_steps.get(next_state, float("inf")):
                    continue

                h = heuristic(next_state, dist_to_s)
                if h is None:
                    continue

                best_steps[next_state] = new_steps
                heapq.heappush(heap, (new_steps + h, new_steps, next_state))

        # print(
        #     f"Section {sec_idx + 1}: {len(start_state)} robots -> {min_steps} steps (states={len(best_steps)})"
        # )
        section_counts.append(min_steps)

    print("Per-section min instructions:", section_counts)
    if all(x is not None for x in section_counts):
        # part 2 = 1182799800
        return math.prod(section_counts)
    return None


print("Part 1:", p1())
print("Part 2:", p2())
