from collections import deque
from functools import reduce
import operator

def parse():
    maps = []
    with open("2026/_input/day10.txt") as f:
        M = set()
        R = set()
        S = set()
        r = 0
        for line in [l.strip() for l in f.readlines()]:
            
            if line == '':
                maps.append((M.copy(), R.copy(), S.copy()))
                M = set()
                R = set()
                S = set()
                r = 0
                continue
                
            for c, char in enumerate(line):
                if char == '@':
                    R.add((r, c))
                    M.add((r, c))
                    continue
                if char == '.':
                    M.add((r, c))
                    continue
                if char == 'S':
                    S.add((r, c))
                    M.add((r, c))
                    continue
            r += 1
        maps.append((M.copy(), R.copy(), S.copy()))      
        f.close()
    return maps

def describe_map(map):
    print("path:", len(map[0]))
    print("robots:", len(map[1]))
    print("safes:", len(map[2]))

maps = parse()

def get_to_safe(path, start, goals):
    Q = deque({(start, 0)})
    V = set()
    while Q:

        p, cost = Q.popleft()

        if p in V:
            continue
        V.add(p)

        if p in goals:
            return cost
        
        r, c = p
        for dr, dc in [(1,0),(-1,0),(0,1),(0,-1)]:
            n = r + dr, c + dc
            if n in path:
                Q.append((n, cost + 1))

import heapq
from collections import deque

DIRS = [(1, 0), (-1, 0), (0, 1), (0, -1)]

def get_everyone_safe(path, starts, goals):
    # distance from every cell to its nearest goal (one multi-source BFS)
    dist = {g: 0 for g in goals}
    Q = deque(goals)
    while Q:
        r, c = Q.popleft()
        for dr, dc in DIRS:
            n = (r + dr, c + dc)
            if n in path and n not in dist:
                dist[n] = dist[(r, c)] + 1
                Q.append(n)
    if any(s not in dist for s in starts):
        return None  # someone can never reach a goal

    def h(state):
        return max(dist[p] for p in state)

    start = frozenset(starts)
    best = {start: 0}
    heap = [(h(start), 0, start)]
    while heap:
        _, cost, state = heapq.heappop(heap)
        if cost > best[state]:
            continue  # stale entry
        if all(p in goals for p in state):
            return cost
        for dr, dc in DIRS:
            new_state = frozenset(
                (r + dr, c + dc) if (r + dr, c + dc) in path else (r, c)
                for r, c in state
            )
            if cost + 1 < best.get(new_state, float('inf')):
                best[new_state] = cost + 1
                heapq.heappush(heap, (cost + 1 + h(new_state), cost + 1, new_state))
    return None

def part1():
    totals = []
    for map in maps:

        describe_map(map)

        path, robots, safes = map
        costs = 0
        #for robot in robots:
        #    costs += get_to_safe(path, robot, safes)
            
        costs = get_everyone_safe(path, robots, safes)
        totals.append(costs)
        print(costs, totals)
    cost = reduce(operator.mul, totals, 1)
    print(cost)

part1()