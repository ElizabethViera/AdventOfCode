listsContents = open("AdventOfCode2024/Day 22/input.txt")
nums = listsContents.read().split("\n")


def mix(n, mix):
    return n ^ mix


def prune(n):
    return n % 16777216


def get_secret(n: int) -> int:  # -> Any:
    times_64 = n * 64
    mixed = mix(n, times_64)
    pruned = prune(mixed)
    divided = pruned // 32
    mixed_two = mix(divided, pruned)
    pruned_two = prune(mixed_two)
    multiplied = pruned_two * 2048
    mixed_three = mix(multiplied, pruned_two)
    pruned_three = prune(mixed_three)
    return pruned_three


result = 0

from itertools import product

possible_changes = [-9, -8, -7, -6, -5, -4, -3, -2, -1, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
combos = list(product(possible_changes, repeat=4))
print(len(combos))

best_banana_sale_total = 0

for i, combo in enumerate(combos):
    if i % 1000 == 0:
        print(i // 1000)
    banana_sale_total = 0
    for num in nums:
        last_four = [-30, -30, -30, -30]
        # run each secret generation until you get to 2000 or have found the combo in the last four, pop and push from last_four for sliding window type behavior
        # sell as soon as condition says to
        # add to banana_sale_total
        secret = int(num)
        ones = secret % 10
        for i in range(2000):
            new_secret = get_secret(secret)
            new_ones = new_secret % 10
            diff = new_ones - ones
            last_four = last_four[1:]
            last_four.append(diff)
            if tuple(last_four) == combo:
                banana_sale_total += new_ones
                break
            secret, ones = new_secret, new_ones
    if banana_sale_total > best_banana_sale_total:  # noqa: PLR1730
        best_banana_sale_total = banana_sale_total
        print("best bananas so far:", best_banana_sale_total)
print(best_banana_sale_total)

# for num in nums:
#     secret = int(num)
#     for i in range(2000):
#         secret = get_secret(secret)
#     result += secret
