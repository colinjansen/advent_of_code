import re

def get_program():
    program = []
    with open("2026/_input/day11.txt") as f:
        for line in f:
            line = line.strip()
            parts = line.split(' if ')

            conditional = None
            if len(parts) == 2:
                m = re.match('acc ([<>]) (-?\d+)', parts[1])
                if m:
                    v = int(m[2])
                    s = m[1]
                    if s == '>':
                        conditional = lambda x, v=v: x > v
                    if s == '<':
                        conditional = lambda x, v=v: x < v

            m = re.match('acc = acc \+ (-?\d+)', parts[0])
            if m:
                v = int(m[1])
                program.append((lambda x, v=v: x + v, conditional))
                continue

            m = re.match('acc = (-?\d+) - acc', parts[0])
            if m:
                v = int(m[1])
                program.append((lambda x, v=v: v - x, conditional))
                continue
    return program

def get_raw_program():
    program = []
    with open("2026/_input/day11.txt") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            op_part, _, cond_part = line.partition(' if ')

            cond = None
            if cond_part:
                m = re.fullmatch(r'acc ([<>]) (-?\d+)', cond_part)
                if not m:
                    raise ValueError(f"bad condition: {line!r}")
                cond = (m[1], int(m[2]))

            if m := re.fullmatch(r'acc = acc \+ (-?\d+)', op_part):
                program.append(('add', int(m[1]), cond))
            elif m := re.fullmatch(r'acc = (-?\d+) - acc', op_part):
                program.append(('sub', int(m[1]), cond))
            else:
                raise ValueError(f"bad instruction: {line!r}")
    return program

def run(program, x):
    for p, c in program:
        if not c or c(x):
            x = p(x)
    return x

INF = 10**30

def apply(m, kind, v):
    if kind == 'add':
        return [(a + v, b + v, c) for a, b, c in m]
    return [(v - b, v - a, c) for a, b, c in m]

def restrict(m, lo, hi):
    return [(max(a, lo), min(b, hi), c) for a, b, c in m if max(a, lo) <= min(b, hi)]

def combine(*ms):
    ev = {}
    for m in ms:
        for a, b, c in m:
            ev[a] = ev.get(a, 0) + c
            ev[b + 1] = ev.get(b + 1, 0) - c
    out, cur, keys = [], 0, sorted(ev)
    for k, nxt in zip(keys, keys[1:]):
        cur += ev[k]
        if cur:
            out.append((k, nxt - 1, cur))
    return out

def count_solutions(program, target):
    m = [(-INF, INF, 1)]
    for kind, v, cond in program:
        if cond is None:
            m = apply(m, kind, v)
            continue
        op, t = cond
        if op == '>':
            yes, no = restrict(m, t + 1, INF), restrict(m, -INF, t)
        else:
            yes, no = restrict(m, -INF, t - 1), restrict(m, t, INF)
        m = combine(apply(yes, kind, v), no)
    return sum(c for a, b, c in m if a <= target <= b)

print(run(get_program(), 2026))
print(count_solutions(get_raw_program(), 2026))