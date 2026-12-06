listsContents = open("AdventOfCode2026/Day 4/input.txt")
arr = listsContents.read().split("\n")


def makeString(l: str, soFar: str):
    if len(l) == 0:
        return soFar
    if l[0] != "?":
        return makeString(l[1:], soFar + l[0])
    else:
        return [makeString(l[1:], soFar + x) for x in "roygbv"]


def min_letters(s: set[str]):
    smallest = 7
    for word in s:
        if len(set(word)) < smallest:
            smallest = len(set(word))
            best = set(word)
    return smallest, best


import re

total = 0
for line in arr:
    result = str(makeString(line, ""))
    stripped = re.sub(r"[\[\]']", "", result)
    flattened_result = stripped.split(", ")
    # flattened_result = an array of strings that match the line
    set_of_flattened_result = set(flattened_result)
    if len(set_of_flattened_result) == 1:
        total += 1
        continue
    else:
        length, minimal_letters = min_letters(set_of_flattened_result)
        print(minimal_letters)
