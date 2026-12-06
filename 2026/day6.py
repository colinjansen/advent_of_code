import math
from collections import defaultdict, deque

M = defaultdict(set)
with open("2026/_input/day6.txt") as f:
    for line in f:
        c, others = line.strip().split("-")
        others = others.split(",")
        M[c].update(others)
        for o in others:
            M[o].add(c)


def part1():
    C = [m for m, n in M.items() if len(n) == 2]
    D = {c: 0 for c in C}
    Q = deque(C)
    while Q:
        l = Q.popleft()
        for c in M[l]:
            if c not in D:
                D[c] = D[l] + 1
                Q.append(c)
    id = max(D, key=D.get)
    return id, D[id]


def fill_distances(start, M):
    distances = {}
    distances[start] = 0
    Q = deque({start})
    while Q:
        current = Q.popleft()
        for neighbour in M[current]:
            if neighbour not in distances:
                distances[neighbour] = distances[current] + 1
                Q.append(neighbour)
    return distances


def find_alignment(src, dst):
    # The 8 symmetries of a square: 4 rotations, and the same 4 mirrored
    for orient in [
        lambda x, y: (x, y),  # identity
        lambda x, y: (-y, x),  # rotate 90
        lambda x, y: (-x, -y),  # rotate 180
        lambda x, y: (y, -x),  # rotate 270
        lambda x, y: (-x, y),  # mirror x
        lambda x, y: (x, -y),  # mirror y
        lambda x, y: (y, x),  # transpose
        lambda x, y: (-y, -x),  # anti-transpose
    ]:
        ox, oy = orient(*src[0])
        dx, dy = dst[0][0] - ox, dst[0][1] - oy

        def align(p, orient=orient, dx=dx, dy=dy):
            x, y = orient(*p)
            return x + dx, y + dy

        if all(align(s) == d for s, d in zip(src, dst)):
            return align
    return None


def part2(target_id):
    corners = [m for m, n in M.items() if len(n) == 2]
    side_length = int(math.sqrt(len(M)))

    c1 = corners[0]  # pick any corner to start
    d1 = fill_distances(c1, M)

    c2 = next(n for n in corners if d1[n] == side_length - 1)
    d2 = fill_distances(c2, M)

    def get_coords(n):
        return (
            (d1[n] + d2[n] - (side_length - 1)) // 2,
            (d1[n] - d2[n] + (side_length - 1)) // 2,
        )

    align = find_alignment(
        [
            get_coords("1"),
            get_coords("2"),
            get_coords("3"),
        ],
        [
            (47, 30),  # The light with ID 1 goes at coordinates 47,30.
            (29, 59),  # The light with ID 2 goes at coordinates 29,59.
            (56, 35),  # The light with ID 3 goes at coordinates 56,35.
        ],
    )

    return align(get_coords(target_id))


mid, dist = part1()

print("part 1:", mid, "part 2:", part2("2026"))
