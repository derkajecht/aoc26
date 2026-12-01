#!/usr/bin/env python3
import operator
import math

with open("input.txt", "r", encoding="UTF-8") as file:
    data = file.read()
    data = data.strip().split("\n")


def main():
    # add values to dict and count the number of times they appear
    seen = {}
    for i in data:
        if i not in seen:
            seen[i] = 1
        else:
            seen[i] += 1

    # sort dict in descending order
    # seen = sorted(seen.items(), key=operator.itemgetter(1), reverse=True)[:3]

    # very ugly way to computer this, but whatevs
    # return int(seen[0][0]) * int(seen[1][0]) * int(seen[2][0])  # 71020800

    # =============== PART TWO ===============

    # find the least common ID's from the list
    seen = sorted(seen.items(), key=operator.itemgetter(1), reverse=False)[:3]
    return int(seen[0][0]) * int(seen[1][0]) * int(seen[2][0])  # 31507434

    # two star and the dream police


print(main())
