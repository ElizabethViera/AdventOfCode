fileContents = open("AdventOfCode2021/Day 25/input.txt")
arr = fileContents.read().split("\n")

right_cucumbers = set()
down_cucumbers = set()
ROWS = len(arr)
COLS = len(arr[0])

for r, row in enumerate(arr):
    for c, char in enumerate(row):
        match char:
            case ">":
                right_cucumbers.add((r, c))
            case "v":
                down_cucumbers.add((r, c))


def add_pts(a, b):
    return (a[0] + b[0], a[1] + b[1])


def take_turn(moving_right: set[tuple[int, int]], moving_down: set[tuple[int, int]]):
    new_moving_right = set()
    new_moving_down = set()
    for right in moving_right:
        new_right = add_pts(right, (0, 1))
        if new_right[1] == COLS:
            new_right = (new_right[0], 0)
        if new_right in moving_down or new_right in moving_right:
            new_moving_right.add(right)
        else:
            new_moving_right.add(new_right)
    for down in moving_down:
        new_down = add_pts(down, (1, 0))
        if new_down[0] == ROWS:
            new_down = (0, new_down[1])
        if new_down in moving_down or new_down in new_moving_right:
            new_moving_down.add(down)
        else:
            new_moving_down.add(new_down)
    return new_moving_right, new_moving_down


def print_cucumbers(down, right):
    for r in range(ROWS):
        for c in range(COLS):
            if (r, c) in down:
                print("v", end="")
            elif (r, c) in right:
                print(">", end="")
            else:
                print(".", end="")
        print("")


counter = 0
while True:
    counter += 1
    new_right_cucumbers, new_down_cucumbers = take_turn(right_cucumbers, down_cucumbers)
    if new_right_cucumbers == right_cucumbers and new_down_cucumbers == down_cucumbers:
        break
    else:
        right_cucumbers, down_cucumbers = new_right_cucumbers, new_down_cucumbers
print(counter)
