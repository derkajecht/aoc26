#!/usr/bin/env python3
from pathlib import Path

raw = Path(__file__).with_name("example.txt").read_text(encoding="utf-8").strip()
lines = raw.splitlines()


def p1():
    pass


def p2():
    pass


print("Part 1:", p1())
print("Part 2:", p2())
