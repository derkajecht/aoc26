#!/usr/bin/env python3
from pathlib import Path
from itertools import islice, count

raw = Path(__file__).with_name("input.txt").read_text(encoding="utf-8").strip()
lines = raw.splitlines()

_, seed = lines[0].split(": ")
_, pass_start = lines[1].split(": ")
start = int(pass_start)
_, pass_len = lines[2].split(": ")
pass_len = int(pass_len)

stop = start + pass_len


def p1():
    result = ""
    # add the seed to result
    result += seed
    # lifo queue to store values and then pop out to add onto the string
    stack = []

    # iterate through the string, adding all chars up to (i * 2) + 1 onto the stack and then popping back to the result
    for i in range(0, stop):
        # for i in range(0, 10):
        for j in result[i : (i * 2) + 1]:
            stack.append(j)
        while stack:
            result += stack.pop()

    # part 1 = wwqbhmqjcgmbhjcgw
    return result[start - 1 : stop]


def p2():
    pass


print("Part 1:", p1())
print("Part 2:", p2())
