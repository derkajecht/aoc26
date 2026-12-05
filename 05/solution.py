#!/usr/bin/env python3
from pathlib import Path
import itertools
from collections import deque

raw = Path(__file__).with_name("input.txt").read_text(encoding="utf-8").strip()

buttons = []
for line in raw.splitlines():
    buttons = [token.strip("[]") for token in line.split()]


def press(screen, button):
    if button == "bksp":
        screen //= 10
    elif button == "oct":
        screen = int(format(screen, "o"))
    elif button.startswith("/"):
        screen //= int(button[1:])
    elif button.startswith("*"):
        screen *= int(button[1:])
    elif "->" in button:
        temp = str(screen)
        old, new = button.split("->")
        temp = temp.replace(old, new)
        screen = int(temp)
    elif button.isdigit():
        screen = screen * 10 + int(button)
    else:
        raise ValueError(f"Unknown button: {button}")

    return screen


def p1():
    total = 0
    # get all possible combinations up to  length 3 from the input
    # iterate through that list
    result = {0}
    for i in range(1, 4):
        for seq in itertools.product(buttons, repeat=i):
            screen = 0
            for btn in seq:
                screen = press(screen, btn)
            result.add(screen)

    total += sum(result)

    # part 1 = 27797
    return total


def p2():
    total = 0
    # get all possible combinations up to from the input
    # iterate through that list
    result = {0}
    queue = deque([0])
    while queue:
        current = queue.popleft()
        for btn in buttons:
            next_val = press(current, btn)
            if next_val <= 9999 and next_val not in result:
                result.add(next_val)
                queue.append(next_val)

    total += sum(result)

    # part 2 = 37974037
    return total


# two star and the dream police

print("Part 1:", p1())
print("Part 2:", p2())
