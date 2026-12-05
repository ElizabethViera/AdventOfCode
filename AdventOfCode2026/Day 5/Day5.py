from sys import setrecursionlimit


setrecursionlimit(10000)


# redacted functions defined here


functions = [
    # redacted
]

# from itertools import permutations, product

all_reachable_numbers: set[int] = set()
all_reachable_numbers.add(0)


def takeStep(a: list[int]):
    if len(a) > 4:
        return
    string_i = "".join([str(x) for x in a])
    int_i = int(string_i)
    all_reachable_numbers.add(int_i)
    for f in functions:
        new_number = f(a)
        if new_number == a:
            continue
        string_new_number = "".join([str(x) for x in new_number])
        int_new_number = int(string_new_number)
        if int_new_number in all_reachable_numbers:
            continue
        takeStep(new_number)
    return


takeStep([0])
print(sum(all_reachable_numbers))

# one_buttons = permutations(functions, 1)
# two_buttons = product(functions, repeat=2)
# three_buttons = product(functions, repeat=3)

# for b in one_buttons:
#     result_list = b[0]([0])
#     string_i = "".join([str(x) for x in result_list])
#     int_i = int(string_i)

#     all_reachable_numbers.add(int_i)

# for b2 in two_buttons:
#     f1 = b2[0]
#     f2 = b2[1]
#     result_list = f2(f1([0]))
#     string_i = "".join([str(x) for x in result_list])
#     int_i = int(string_i)
#     all_reachable_numbers.add(int_i)

# for b3 in three_buttons:
#     f1 = b3[0]
#     f2 = b3[1]
#     f3 = b3[2]
#     result_list = f3(f2(f1([0])))
#     string_i = "".join([str(x) for x in result_list])
#     int_i = int(string_i)
#     all_reachable_numbers.add(int_i)

# print(sum(all_reachable_numbers))
