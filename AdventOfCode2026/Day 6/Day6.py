listsContents = open("AdventOfCode2026/Day 6/input.txt")
arr = listsContents.read().split("\n")

conns = dict()

for line in arr:
    left, right = line.split("-")
    left_int = int(left)
    right_list = [int(x) for x in right.split(",")]
    # print(left_int, right_list)
    if left_int not in conns:
        conns[left_int] = []
    for i in right_list:
        conns[left_int].append(i)
        if i not in conns:
            conns[i] = []
        conns[i].append(left_int)
for k in conns:
    conns[k] = sorted(conns[k])


def getDiagonals(edges):
    diagonals = dict()
    for edge in edges:
        neighbors = edges[edge]
        intermediaries = dict()
        for neighbor in neighbors:
            extra_neighbors = edges[neighbor]
            for extra_neighbor in extra_neighbors:
                if extra_neighbor not in intermediaries:
                    intermediaries[extra_neighbor] = []
                intermediaries[extra_neighbor].append(neighbor)
        for i in intermediaries:
            if len(intermediaries[i]) == 2:
                if edge not in diagonals:
                    diagonals[edge] = []
                diagonals[edge].append(i)
    for k in edges:
        for j in edges[k]:
            diagonals[k].append(j)
    return diagonals


diagonals = getDiagonals(conns)
# print(diagonals)


def shortestPaths(source, edges):
    to_visit = [source]
    distances = dict()
    distances[source] = 0
    while to_visit != []:
        visiting = to_visit.pop(0)
        # print(len(to_visit), len(distances))
        neighbors = edges[visiting]
        for neighbor in neighbors:
            if neighbor in distances:
                continue
            else:
                distances[neighbor] = distances[visiting] + 1
                to_visit.append(neighbor)
    return distances


all_paths = shortestPaths(2026, conns)
all_paths_to_diags = shortestPaths(2026, diagonals)
# print(all_paths_to_diags[1], all_paths_to_diags[2], all_paths_to_diags[3])

one_coords = (47, 30)
two_coords = (29, 59)
three_coords = (56, 35)


def getManhattan(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def getSquare(a, b):
    return max(abs(a[0] - b[0]), abs(a[1] - b[1]))


for i in range(-1000, 1000):
    for j in range(-1000, 1000):
        candidate_2026_loc = (i, j)
        if (
            getManhattan(one_coords, candidate_2026_loc) == all_paths[1]
            and getManhattan(two_coords, candidate_2026_loc) == all_paths[2]
            and getManhattan(three_coords, candidate_2026_loc) == all_paths[3]
        ):
            print(
                i,
                j,
                getSquare(one_coords, candidate_2026_loc),
                all_paths_to_diags[1],
            )

# def pop_to_center(g):
#     marked_for_deletion = []
#     for k in g:
#         if len(g[k]) == 2 or len(g[k]) == 3:
#             marked_for_deletion.append(k)
#     print(marked_for_deletion)
#     for m in marked_for_deletion:
#         for n in g[m]:
#             g[n] = [l for l in g[n] if l != m]
#         del g[m]
#     return g

# For part 1 just pop_to_center until one item left
# print(len(conns))
# pop_to_center(conns)
# print(len(conns))
