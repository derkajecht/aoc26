#!/usr/bin/env python3
from pathlib import Path
import re

raw = Path(__file__).with_name("input.txt").read_text(encoding="utf-8").strip()
lines = raw.strip().splitlines()


def unc_add(acc, val):
    return acc + val


def unc_sub(acc, val):
    return val - acc


def cond_add_lt(acc, val, thresh):
    return acc + val if acc < thresh else acc


def cond_add_gt(acc, val, thresh):
    return acc + val if acc > thresh else acc


def cond_sub_lt(acc, val, thresh):
    return val - acc if acc < thresh else acc


def cond_sub_gt(acc, val, thresh):
    return val - acc if acc > thresh else acc


DISPATCH = {
    re.compile(r"^(?:acc\s*=\s*)?acc\s*\+\s*(-?\d+)$"): unc_add,
    re.compile(r"^(?:acc\s*=\s*)?(-?\d+)\s*-\s*acc$"): unc_sub,
    re.compile(
        r"^(?:acc\s*=\s*)?acc\s*\+\s*(-?\d+)\s+if\s+acc\s*<\s*(-?\d+)$"
    ): cond_add_lt,
    re.compile(
        r"^(?:acc\s*=\s*)?acc\s*\+\s*(-?\d+)\s+if\s+acc\s*>\s*(-?\d+)$"
    ): cond_add_gt,
    re.compile(
        r"^(?:acc\s*=\s*)?(-?\d+)\s*-\s*acc\s+if\s+acc\s*<\s*(-?\d+)$"
    ): cond_sub_lt,
    re.compile(
        r"^(?:acc\s*=\s*)?(-?\d+)\s*-\s*acc\s+if\s+acc\s*>\s*(-?\d+)$"
    ): cond_sub_gt,
}


def p1(lines, initial_acc):
    acc = initial_acc
    for raw_line in lines:
        line = raw_line.strip()
        if not line:
            continue

        for pattern, handler in DISPATCH.items():
            if match := pattern.match(line):
                args = (int(x) for x in match.groups())
                acc = handler(acc, *args)
                break
        else:
            raise ValueError(f"Unrecognized instruction: {line}")

    return acc


def p2():
    pass


print("Part 1:", p1(lines, 2026))
print("Part 2:", p2())
