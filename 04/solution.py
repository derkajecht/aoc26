#!/usr/bin/env python3

with open("input.txt", "r", encoding="UTF-8") as file:
    data = file.read()
    data1 = data.strip().split("\n")
    data2 = data.replace("\n", "")


def min_pattern_length(barcode):
    for k in range(1, len(barcode) + 1):
        slots = [""] * k
        valid = True

        for i in range(len(barcode)):
            char = barcode[i]
            if char == "?":
                continue

            slot = i % k
            if slots[slot] == "":
                slots[slot] = char
            elif slots[slot] != char:
                valid = False
                break

        if valid:
            return k


def p1():
    sum = 0
    for line in data1:
        temp = min_pattern_length(line)
        sum = sum + (temp or 0)
    # part 1 = 7979
    return sum


def p2():
    temp = min_pattern_length(data2)
    # part 2 = 1724
    return temp


# two star and the dream police - bosh

print(p1())
print(p2())
