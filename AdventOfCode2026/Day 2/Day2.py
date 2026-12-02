from operator import indexOf


fileContents = open("AdventOfCode2026/Day 2/input.txt")
arr = fileContents.read()


def getDist(s: list[str]):
    letters = ["r", "o", "y", "g", "b", "v"]
    position = 0
    our_string = "".join(s)
    for l in our_string:
        position += 1
        while position % 6 != indexOf(letters, l):
            position += 1
    return position


counts = {}
for l in arr:
    if l not in counts:
        counts[l] = 0
    counts[l] += 1

from itertools import permutations

actual_letters_in_input = counts.keys()
all_combos = permutations(actual_letters_in_input, len(actual_letters_in_input))

best_dist = 0
for combo in all_combos:
    test_string = []
    for letter in combo:
        for i in range(counts[letter]):
            test_string.append(letter)
    dist = getDist(test_string)
    if dist > best_dist:
        best_dist = dist
print(best_dist)
