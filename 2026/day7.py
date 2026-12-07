import re
from collections import deque


def parse():
    ats = {}
    with open("2026/_input/day7.txt") as f:
        for line in f:
            m = re.match("(.+) is (.*) from (.*)", line)
            if m:
                ats[m[1]] = (1, *[int(n) for n in m[2].split(',')], m[3])
                continue
            
            m = re.match("(.+) is at (.*)", line)
            if m:
                ats[m[1]] = (2, *[int(n) for n in m[2].split(',')],)
                continue
            
            m = re.match("(.+) is between (.*) and (.*)", line)
            if m:
                ats[m[1]] = (3, m[2], m[3])
                continue
    return ats

A = parse()
P = {}

def calc(id):
    entry = A[id]
    if entry[0] == 1:
        rel = calc(entry[3])
        c = (rel[0]+entry[1], rel[1]+entry[2])
        P[id] = c
        return c
    if entry[0] == 2:
        c = (entry[1], entry[2])
        P[id] = c
        return c
    if entry[0] == 3:
        a = calc(entry[1])
        b = calc(entry[2])
        c = ((a[0] + b[0]) // 2, (a[1] + b[1]) // 2)
        P[id] = c
        return c

coords = calc('SHOVEL')

print(coords)