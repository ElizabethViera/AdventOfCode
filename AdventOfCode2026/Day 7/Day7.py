listsContents = open("AdventOfCode2026/Day 7/input.txt")
arr = listsContents.read().split("\n")

type pos = tuple[int, int]
direct_coords: dict[str, pos] = dict()
betweens: dict[str, list[tuple[str, str]]] = dict()
offsets: dict[str, list[tuple[str, pos]]] = dict()

for line in arr:
    words = line.split(" ")
    if words[2] == "at":
        direct_coords[words[0]] = (
            int(words[-1].split(",")[0]),
            int(words[-1].split(",")[1]),
        )
    elif words[2] == "between":
        if words[0] not in betweens:
            betweens[words[0]] = []
        betweens[words[0]].append((words[-1], words[-3]))
    else:
        tuple_of_offset = (int(words[2].split(",")[0]), int(words[2].split(",")[1]))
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


def getNeighbors(
    visiting: str,
    between: dict[str, list[tuple[str, str]]],
    offsets: dict[str, list[tuple[str, pos]]],
):
    neighbors: list[str] = []
    if visiting in between:
        for n in between[visiting]:
            neighbors.append(n[0])
            neighbors.append(n[1])
    if visiting in offsets:
        for n in offsets[visiting]:
            neighbors.append(n[0])
    return neighbors


def getDistancesToEverythingFromShovel(
    direct_coords: dict[str, pos],
    betweens: dict[str, list[tuple[str, str]]],
    offsets: dict[str, list[tuple[str, pos]]],
    SHOVEL: str,
):
    to_visit = [SHOVEL]
    distances: dict[str, int] = dict()
    distances[SHOVEL] = 0
    while to_visit != []:
        visiting = to_visit.pop(0)
        if visiting in direct_coords:
            continue
        neighbors = getNeighbors(visiting, betweens, offsets)
        for neighbor in neighbors:
            if neighbor in distances:
                continue
            else:
                distances[neighbor] = distances[visiting] + 1
                if neighbor not in direct_coords:
                    to_visit.append(neighbor)
    return distances


def add_pts(a: pos, b: pos) -> pos:
    return (a[0] + b[0], a[1] + b[1])


def get_middle(a: pos, b: pos) -> pos:

    return ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)


def update_distances(
    distances: dict[str, int],
    offsets: dict[str, list[tuple[str, pos]]],
    betweens: dict[str, list[tuple[str, str]]],
    direct_coords: dict[str, pos],
):
    for d in distances:
        if d in offsets:
            for neighbor in offsets[d]:
                neighbor_k = neighbor[0]
                if neighbor_k in direct_coords:
                    direct_coords[d] = add_pts(neighbor[1], direct_coords[neighbor_k])
        if d in betweens:
            for b in betweens[d]:
                neighborA = b[0]
                neighborB = b[1]
                if neighborA in direct_coords and neighborB in direct_coords:
                    middle = get_middle(
                        direct_coords[neighborA], direct_coords[neighborB]
                    )
                    direct_coords[d] = middle
    return direct_coords


distances = getDistancesToEverythingFromShovel(
    direct_coords, betweens, offsets, "SHOVEL"
)
while "SHOVEL" not in direct_coords:
    prev_dist = len(distances)
    distances = update_distances(distances, offsets, betweens, direct_coords)

    distances = getDistancesToEverythingFromShovel(
        direct_coords, betweens, offsets, "SHOVEL"
    )

for d in distances:
    if d in direct_coords:
        print(int(direct_coords[d][0]), int(direct_coords[d][1]))
