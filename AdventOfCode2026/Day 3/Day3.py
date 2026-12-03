listsContents = open("AdventOfCode2026/Day 3/input.txt")
arr = listsContents.read().split("\n")

WIDTH = len(arr[0])
HEIGHT = len(arr)

trees = set()
for r, line in enumerate(arr):
    for c, char in enumerate(line):
        if char == "#":
            coord = (r, c)
            trees.add(coord)


def getTreeSquares(t, trees) -> int:
    # go to remaining hashes in row to the right, check if makes box with them
    result = 0
    treesInRow = {x for x in trees if x[0] == t[0] and x[1] > t[1]}
    for treeInRow in treesInRow:
        distanceToTree = treeInRow[1] - t[1]
        if (t[0] + distanceToTree, t[1]) in trees and (
            t[0] + distanceToTree,
            t[1] + distanceToTree,
        ) in trees:
            result += 1
    return result


def getRotatedTreeSquares(t, trees) -> int:
    result = 0
    possibleTopRightTreesToMakeASquare = {
        x for x in trees if x[0] < t[0] and x[1] > t[1]
    }
    for x in possibleTopRightTreesToMakeASquare:
        # check for bottom left
        checkCoord = (t[0] + (x[1] - t[1]), t[1] - (x[0] - t[0]))
        if checkCoord not in trees:
            continue
        else:
            # check for bottom right
            checkCoord2 = (x[0] - (t[1] - x[1]), x[1] + (t[0] - x[0]))
            if checkCoord2 in trees:
                result += 1
    return result


count = 0
for t in trees:
    count += getTreeSquares(t, trees)
    count += getRotatedTreeSquares(t, trees)
print(count)
