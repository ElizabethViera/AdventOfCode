listsContents = open("AdventOfCode2026/Day 4/input.txt")
arr = listsContents.read().strip("\n")


def min_letters(s: set[str]):
    smallest = 7
    for word in s:
        if len(set(word)) < smallest:
            smallest = len(set(word))
            best = set(word)
    return smallest, best


def onlyHasLetters(s: str, mins: set[str]):
    for c in s:
        if c not in mins:
            return False
    return True


def getBestSubstring(s):
    soFar = ""
    for c in s:
        soFar += c
        attempt = (soFar * (len(s) // len(soFar) + 1))[: len(s)]
        if attempt == s:
            return soFar
    return s


def getBestFromSmallBatch(batch: set[str], length: int):
    bestLength = length
    bestSubstring = ""
    for s in batch:
        bestSubstringOfS = getBestSubstring(s)
        if len(bestSubstringOfS) <= bestLength:
            bestSubstring = bestSubstringOfS
            bestLength = len(bestSubstringOfS)
    return bestSubstring


def allQuestionMarks(s: str):
    return all(c == "?" for c in s)


from itertools import product

total = 0

for line in [arr]:
    # print(i)
    if allQuestionMarks(line):
        total += 1
    else:
        allPossibleFullStrings = list(
            product(
                *[
                    [c] if c in "roygbv" else ["r", "o", "y", "g", "b", "v"]
                    for c in line
                ]
            )
        )
        allPossibleFullStrings = ["".join(t) for t in allPossibleFullStrings]
        print("possibleFullStrings")
        setOfPossibleFullStrings = set(allPossibleFullStrings)
        # length, minimal_letters = min_letters(setOfPossibleFullStrings)
        # print()
        # minus_min_letters = set(
        #     {x for x in setOfPossibleFullStrings if onlyHasLetters(x, minimal_letters)}
        # )
        bestSubstring = getBestFromSmallBatch(setOfPossibleFullStrings, len(line))
        # print(bestSubstring)
        total += len(bestSubstring)
        # print(bestSubstring, ": ", line)
print(total)
