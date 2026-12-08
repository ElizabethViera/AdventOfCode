listsContents = open("AdventOfCode2026/Day 8/input.txt")
arr = listsContents.read()

PASSWORD_START = 60
LENGTH = 8

pointer_at = 0
list_of_letters = [c for c in arr]
while len(list_of_letters) < PASSWORD_START + LENGTH:
    for i in range(2 * pointer_at, pointer_at - 1, -1):
        list_of_letters.append(list_of_letters[i])
    pointer_at += 1

print("".join(list_of_letters[PASSWORD_START - 1 : PASSWORD_START + LENGTH - 1]))
