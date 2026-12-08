import re
from math import isqrt

def parse():
    with open("2026/_input/day8.txt") as f:
        buffer = f.readlines()
        f.close()
    m = re.match("Seed: (.*)\s*Password start: (\d*)\s*Password length: (\d*)", "".join(buffer))
    return m[1], int(m[2]), int(m[3])

def get_chunk(p):
    c, n = 0, 1
    while len(seed)+c < p:
        c += n
        n += 1
    chunk = n - 1
    return chunk, chunk - (len(seed)+c-p)

def get_chunk_fast(p):
    r = p - len(seed)
    n = (isqrt(8*r + 1) - 1) // 2
    if n*(n+1)//2 < r:
        n += 1
    c = n*(n+1)//2
    return n, n - (c - r)

def calc(idx, seed):
    while idx > len(seed):
        chk, off = get_chunk_fast(idx)
        idx = chk+(chk-off)
    return seed[idx-1]

seed, start, length = parse()

part1 = ''.join([calc(i, seed) for i in range(start, start+length)])

start += 100_000_000_000_000
part2 = ''.join([calc(i, seed) for i in range(start, start+length)])

print("part 1:", part1, "part 2:", part2)