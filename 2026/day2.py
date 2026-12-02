from collections import Counter

with open("2026/_input/day2.txt", "r") as f:
    P = f.readline().strip()

DIAL = "roygbv"
N = len(DIAL)
POS = {ch: i for i, ch in enumerate(DIAL)}
START = "r"


def count_steps(program: str, start: str = START) -> int:
    steps, cur = 0, POS[start]
    for ch in program:
        nxt = POS[ch]
        steps += (nxt - cur) % N or N
        cur = nxt
    return steps


def optimize(program: str, start: str = START) -> str:
    counts = Counter(program)
    s = POS[start]
    return "".join(DIAL[(s - i) % N] * counts[DIAL[(s - i) % N]] for i in range(N))


print("part 1:", count_steps(P), "part 2:", count_steps(optimize(P)))
