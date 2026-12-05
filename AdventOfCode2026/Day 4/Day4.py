listsContents = open("AdventOfCode2026/Day 4/input.txt")
arr = listsContents.read().split("\n")


def makeString(l: str, soFar: str):
    if len(l) == 0:
        return soFar
    if l[0] != "?":
        return makeString(l[1:], soFar + l[0])
    else:
        return [makeString(l[1:], soFar + x) for x in "roygbv"]

def buildUpToString(goalSet):
    
    
import re

total = 0
for line in arr[:2]:
    result = str(makeString(line, ""))
    stripped = re.sub(r"[\[\]']", "", result)
    flattened_result = stripped.split(", ")
    # flattened_result = an array of strings that match the line
    set_of_flattened_result = set(flattened_result)
    if len(set_of_flattened_result) == 1:
        total += 1
        continue
    else:
        #dynamic programming babyyyy
        
