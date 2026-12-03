import heapq
from collections import deque


def get_map(part2=False):
    map = set()
    keys = {}
    doors = {}
    me = (0, 0)
    with open("2019/_input/day18.txt") as f:
        for r, line in enumerate(f.read().splitlines()):
            for c, char in enumerate(line):
                if ord(char) >= 97 and ord(char) <= 122:
                    keys[(r, c)] = char
                if ord(char) >= 65 and ord(char) <= 90:
                    doors[(r, c)] = char.lower()
                if char == "@":
                    me = (r, c)
                if char not in "#":
                    map.add((r, c))
    if part2:
        r, c = me
        me = [(r + 1, c + 1), (r + 1, c - 1), (r - 1, c + 1), (r - 1, c - 1)]
        for p in [(r, c + 1), (r, c - 1), (r - 1, c), (r + 1, c)]:
            map.discard(p)

    return map, keys, doors, me


def directions(p):
    return [(p[0] + 1, p[1]), (p[0], p[1] + 1), (p[0] - 1, p[1]), (p[0], p[1] - 1)]


def gen_mappings(pos, map, keys, doors):
    V = {pos}
    Q = deque([(pos, [], 0)])
    M = {}
    while Q:
        c, d, dist = Q.popleft()
        for p in directions(c):
            if p in V or p not in map:
                continue
            V.add(p)
            nd = d + [doors[p]] if p in doors else d
            if p in keys:
                M[(pos, p)] = (keys[p], nd, dist + 1)
            Q.append((p, nd, dist + 1))
    return M


def shortest_path(me, mappings, keys):

    Q = [(0, me, frozenset())]
    V = set()
    while Q:
        cost, pos, have = heapq.heappop(Q)

        if (pos, have) in V:
            continue
        V.add((pos, have))

        if have.issuperset(keys.values()):
            return cost

        for new_pos, key, dist in [
            (b, k, c)
            for (a, b), (k, d, c) in mappings.items()
            if a == pos and k not in have and have.issuperset(d)
        ]:
            heapq.heappush(Q, (cost + dist, new_pos, have | {key}))


def shortest_path_multi(r, mappings, keys):

    Q = [(0, tuple(r), frozenset())]

    V = set()
    while Q:
        cost, robots, have = heapq.heappop(Q)

        if (robots, have) in V:
            continue
        V.add((robots, have))

        if have.issuperset(keys.values()):
            return cost

        for i, pos in enumerate(robots):
            for new_pos, key, dist in [
                (b, k, c)
                for (a, b), (k, d, c) in mappings.items()
                if a == pos and k not in have and have.issuperset(d)
            ]:
                new = robots[:i] + (new_pos,) + robots[i + 1 :]
                heapq.heappush(Q, (cost + dist, new, have | {key}))


def part1():
    map, keys, doors, me = get_map()
    M = {}
    for pos in [*keys, me]:
        M.update(gen_mappings(pos, map, keys, doors))
    return shortest_path(me, M, keys)


def part2():
    map, keys, doors, robots = get_map(part2=True)
    M = {}
    for pos in [*keys, *robots]:
        M.update(gen_mappings(pos, map, keys, doors))
    return shortest_path_multi(robots, M, keys)


print("part 1:", part1(), "part 2:", part2())
