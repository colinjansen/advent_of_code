import heapq
from collections import deque


def parse():
    portals = {}
    paths = set()
    H = 0
    W = 0
    with open("2019/_input/day20.txt") as f:
        for r, line in enumerate(f.readlines()):
            H += 1
            W = 0
            for c, char in enumerate(line):
                W += 1
                if char == ".":
                    paths.add((r, c))
                if ord(char) >= 65 and ord(char) <= 92:
                    portals[(r, c)] = char
    return portals, paths, W - 1, H - 1  # shift to zero based


def find_groups(pos1):
    px, py = pos1
    # find cooresponding portal
    for dx, dy in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
        pos2 = (px + dx, py + dy)
        if pos2 in portals:
            # which direction is it facing?
            for dx, dy in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
                pos3 = (pos1[0] + dx, pos1[1] + dy)
                pos4 = (pos2[0] + dx, pos2[1] + dy)
                s = sorted([pos1, pos2])
                name = portals[s[0]] + portals[s[1]]
                if pos3 in paths:
                    return pos3, name
                if pos4 in paths:
                    return pos4, name


def group_portals(portals, width, height):
    P = {}
    for portal in portals:
        entry, name = find_groups(portal)
        outer = (
            entry[0] == 2
            or entry[0] == height - 2
            or entry[1] == 2
            or entry[1] == width - 2
        )
        P[entry] = (name, outer)
    return P


def get_portal(name):
    for p, v in portals.items():
        if v[0] == name:
            return p


def get_all_shortest_paths(paths, portals):
    P = {}
    for portal in portals:
        P[portal] = get_shortest_paths(paths, portal, portals)
    return P


def get_shortest_paths(paths, start, portals):
    Q = deque({(start, 0)})
    V = {}
    found = {}
    while Q:
        cur, cost = Q.popleft()
        if cur in V:
            continue
        V[cur] = cost
        for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            n = (cur[0] + dx, cur[1] + dy)
            if n in portals and n != start:
                found.setdefault(n, cost + 1)
                continue
            if n in paths:
                Q.append((n, cost + 1))
    return found


def teleport(p, portals):
    for coords, info in portals.items():
        if info[0] == portals[p][0] and coords != p:

            # adjust the level depending on whether we're
            level_delta = 1 if info[1] else -1

            # going through an inner or an outer portal
            # add a step for the teleportation
            return coords, 1, level_delta

    # AA / ZZ have no partner
    return p, 0, 0


def find_route(start, end, paths, with_levels=False):
    Q = [(0, start, 0)]
    V = set()
    while Q:
        cost, pos, level = heapq.heappop(Q)

        if pos == end and level == 0:
            return cost

        if (pos, level) in V:
            continue
        V.add((pos, level))

        for new_pos, dist in paths[pos].items():

            # change position to the portals other side
            dest, dist_delta, level_delta = teleport(new_pos, portals)

            # no outer portals at level zero
            if with_levels and level == 0 and level_delta == -1:
                continue

            # negate and level delta if we aren't tracking it
            if not with_levels:
                level_delta = 0

            heapq.heappush(Q, (cost + dist + dist_delta, dest, level + level_delta))
    return None


# parse our that monster
portals, paths, width, height = parse()

# extract portal information
portals = group_portals(portals, width, height)

# get the coordinates for the start and end points
start = get_portal("AA")
end = get_portal("ZZ")

# create an adjaceny matrix of src -> dest distances
paths = get_all_shortest_paths(paths, portals)

print(
    "part 1:",
    find_route(start, end, paths),
    "part 2:",
    find_route(start, end, paths, True),
)
