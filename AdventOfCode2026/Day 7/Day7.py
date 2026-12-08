listsContents = open("AdventOfCode2026/Day 7/input.txt")
arr = listsContents.read().split("\n")


direct_coords = dict()
betweens = dict()
offsets = dict()
edges = dict()

for line in arr:
    words = line.split(" ")
    if words[2] == "at":
        direct_coords[words[0]] = (
            int(words[-1].split(",")[0]),
            int(words[-1].split(",")[1]),
        )
    elif words[2] == "between":
        betweens[words[0]] = [words[-1], words[-3]]
    else:
        tuple_of_offset = (int(words[2].split(",")[0]), int(words[2].split(",")[0]))
        if words[0] not in offsets:
            offsets[words[0]] = []
        offsets[words[0]].append((words[-1], tuple_of_offset))
        if words[-1] not in offsets:
            offsets[words[-1]] = []
        offsets[words[-1]].append(
            (
                words[0],
                (-1 * tuple_of_offset[0], -1 * tuple_of_offset[1]),
            )
        )
print(direct_coords, betweens, offsets)
