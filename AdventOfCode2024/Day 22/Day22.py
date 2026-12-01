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


secrets_dict = dict()
for num in nums:
    secret = int(num)
    num_list = [secret]
    for i in range(2000):
        secret = get_secret(secret)
        num_list.append(secret)
    secrets_dict[num] = num_list

ones_dict = dict()
for num in nums:
    ones_list = []
    for s in secrets_dict[num]:
        ones_list.append(s % 10)
    ones_dict[num] = ones_list

diffs = dict()
for num in nums:
    diff_list = []
    for i, o in enumerate(ones_dict[num][1:]):
        diff_list.append(ones_dict[num][i + 1] - ones_dict[num][i])
    diffs[num] = diff_list

diff_combos = dict()
for num in nums:
    combo_set = set()
    for i in range(1997):
        combo_set.add(tuple(diffs[num][i : i + 4]))
    diff_combos[num] = combo_set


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
        if combo not in diff_combos[num]:
            continue
        last_four = [-30, -30, -30, -30]
        # run each secret generation until you get to 2000 or have found the combo in the last four, pop and push from last_four for sliding window type behavior
        # sell as soon as condition says to
        # add to banana_sale_total
        for i in range(2000):
            last_four = last_four[1:]
            last_four.append(diffs[num][i])
            if tuple(last_four) == combo:
                banana_sale_total += ones_dict[num][i + 1]
                break
    if banana_sale_total > best_banana_sale_total:  # noqa: PLR1730
        best_banana_sale_total = banana_sale_total
        print("best bananas so far:", best_banana_sale_total, combo)
print(best_banana_sale_total)

# for num in nums:
#     secret = int(num)
#     for i in range(2000):
#         secret = get_secret(secret)
#     result += secret
