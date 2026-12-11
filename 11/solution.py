#!/usr/bin/env python3
from pathlib import Path
import re

raw = Path(__file__).with_name("input.txt").read_text(encoding="utf-8").strip()
lines = raw.strip().splitlines()


# pattern -> (arithmetic form, guard operator)
#   form: "add" for acc = acc + X, "sub" for acc = X - acc
#   op:   None, "<" (fires when acc < Y) or ">" (fires when acc > Y)
DISPATCH = {
    re.compile(r"^(?:acc\s*=\s*)?acc\s*\+\s*(-?\d+)$"): ("add", None),
    re.compile(r"^(?:acc\s*=\s*)?(-?\d+)\s*-\s*acc$"): ("sub", None),
    re.compile(r"^(?:acc\s*=\s*)?acc\s*\+\s*(-?\d+)\s+if\s+acc\s*<\s*(-?\d+)$"): (
        "add",
        "<",
    ),
    re.compile(r"^(?:acc\s*=\s*)?acc\s*\+\s*(-?\d+)\s+if\s+acc\s*>\s*(-?\d+)$"): (
        "add",
        ">",
    ),
    re.compile(r"^(?:acc\s*=\s*)?(-?\d+)\s*-\s*acc\s+if\s+acc\s*<\s*(-?\d+)$"): (
        "sub",
        "<",
    ),
    re.compile(r"^(?:acc\s*=\s*)?(-?\d+)\s*-\s*acc\s+if\s+acc\s*>\s*(-?\d+)$"): (
        "sub",
        ">",
    ),
}


def parse_line(line):
    """-> (kind, const, op, thresh) for one instruction."""
    for pattern, (kind, op) in DISPATCH.items():
        if match := pattern.match(line):
            const = int(match.group(1))
            thresh = int(match.group(2)) if op is not None else None
            return kind, const, op, thresh
    raise ValueError(f"Unrecognized instruction: {line}")


def apply(instr, acc):
    """The value after running one instruction."""
    kind, const, op, thresh = instr
    if op == "<":
        fires = acc < thresh
    elif op == ">":
        fires = acc > thresh
    else:
        fires = True
    if not fires:
        return acc
    return acc + const if kind == "add" else const - acc


def merge(intervals):
    """Sort and fuse overlapping or touching intervals."""
    out = []
    for lo, hi in sorted(intervals):
        if lo > hi:
            continue
        if out and lo <= out[-1][1] + 1:
            out[-1] = (out[-1][0], max(out[-1][1], hi))
        else:
            out.append((lo, hi))
    return out


def preimage(instr, intervals):
    """The acc values that the instruction maps into `intervals`.

    A guard fires on part of the range and is skipped on the rest, so the
    preimage of an interval is up to two intervals.
    """
    kind, const, op, thresh = instr
    out = []
    for lo, hi in intervals:
        # the value after the instruction is acc + const (add) or const - acc (sub)
        if kind == "add":
            moved = (lo - const, hi - const)
        else:
            moved = (const - hi, const - lo)
        if op == "<":
            # fires when acc < thresh, skipped when acc >= thresh
            out.append((moved[0], min(moved[1], thresh - 1)))
            out.append((max(lo, thresh), hi))
        elif op == ">":
            # fires when acc > thresh, skipped when acc <= thresh
            out.append((max(moved[0], thresh + 1), moved[1]))
            out.append((lo, min(hi, thresh)))
        else:
            out.append(moved)
    return merge(out)


def p1(lines, initial_acc):
    acc = initial_acc
    for raw_line in lines:
        line = raw_line.strip()
        if not line:
            continue
        acc = apply(parse_line(line), acc)
    # part 1 = 243519739
    return acc


def p2_intervals(lines, target):
    """The starting values that end at `target`, as disjoint intervals.

    Run the program backwards: the set of acc values that lead to the target
    is a union of intervals, and each instruction's preimage of that set is
    again a union of intervals.  Nothing bounds the location IDs, so this is
    exact rather than a scan of some window.
    """
    instrs = [parse_line(line.strip()) for line in lines if line.strip()]
    intervals = [(target, target)]
    for instr in reversed(instrs):
        intervals = preimage(instr, intervals)
    return intervals


def p2(lines, target):
    """Count the starting values that end at `target`."""
    # part 2 = 213082078246984
    return sum(hi - lo + 1 for lo, hi in p2_intervals(lines, target))


print("Part 1:", p1(lines, 2026))
print("Part 2:", p2(lines, 2026))
