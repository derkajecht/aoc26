#!/usr/bin/env python3
from pathlib import Path
import math

raw = Path(__file__).with_name("input.txt").read_text(encoding="utf-8").strip()
lines = raw.splitlines()

_, seed = lines[0].split(": ")
_, pass_start = lines[1].split(": ")
start = int(pass_start)
_, pass_len = lines[2].split(": ")
p_len = int(pass_len)

stop = start + p_len


def locate(index):
    # number of complete chunks before index
    k = (math.isqrt(len(seed) * index + 1) - 1) // 2

    # index inside the current chunk (which has length k + 1)
    offset = index - (k * (k + 1) // 2)
    return k, offset


def get_char_at(idx):
    while idx >= len(seed):
        rem = idx - len(seed)
        step, offset = locate(rem)

        idx = (2 * step) - offset
    return seed[idx]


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


def refined_p1():
    result = ""
    for i in range(start - 1, stop):
        result = result + (get_char_at(i) or "None")

    return result


def p2():
    new_start = (start + 100000000000000) - 1
    result = ""

    for i in range(new_start, new_start + p_len):
        result = result + (get_char_at(i) or "None")

    # part 2 = hjcmgwqbhjjqmgwq
    return result


print("Part 1:", p1())
print("Refined Part 1:", p1())
print("Part 2:", p2())
