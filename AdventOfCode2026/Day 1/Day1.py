listsContents = open("AdventOfCode2026/Day 1/input.txt")
nums = listsContents.read().split("\n")

num_dict = dict()

for num in nums:
    int_num = int(num)
    if int_num not in num_dict:
        num_dict[int_num] = 0
    num_dict[int_num] += 1

sorted_dict = {k: v for k, v in sorted(num_dict.items(), key=lambda item: item[1])}

# print(sorted_dict)

# I just printed the whole thing and copied the last three into the below print statement and then the first three.
# print(<<redacted>>*<<redacted>>*<<redacted>>)
# print(<<redacted>>*<<redacted>>*<<redacted>>)
