#!/usr/bin/env python3

with open("input.txt", "r", encoding="UTF-8") as file:
    data = file.read()
    data = data.strip()

# data = "rrr"
waypoints = ["r", "o", "y", "g", "b", "v"]


def p1():
    step_count = 1
    cur_pos = 1
    i = 0

    while i < len(data):
        step_count += 1
        cur_pos = (cur_pos + 1) % len(waypoints)
        if waypoints[cur_pos] == data[i]:
            i += 1

    return step_count


# PART 1 = 3225


def p2():
    result = 6 * len(data) - 5
    return result


# PART 2 = 5455


print(len(data))
print(p1())
print(p2())
