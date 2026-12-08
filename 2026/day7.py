import re

import sympy as sp

RELATIVE_TO = 1
ABSOLUTE = 2
IN_BETWEEN = 3


def parse():
    data = {}

    def check(x):
        if x not in data:
            data[x] = []

    with open("2026/_input/day7.txt") as f:
        for line in f:
            m = re.match("(.+) is (.*) from (.*)", line)
            if m:
                check(m[1])
                data[m[1]].append(
                    (RELATIVE_TO, *[int(n) for n in m[2].split(",")], m[3]),
                )
                continue

            m = re.match("(.+) is at (.*)", line)
            if m:
                check(m[1])
                data[m[1]].append(
                    (ABSOLUTE, *[int(n) for n in m[2].split(",")]),
                )
                continue

            m = re.match("(.+) is between (.*) and (.*)", line)
            if m:
                check(m[1])
                data[m[1]].append(
                    (IN_BETWEEN, m[2], m[3]),
                )
                continue
    f.close()

    return data


def calc(id, data, known_points):
    if id in known_points:
        return known_points[id]
    if id not in data:
        return None
    for entry in data[id]:
        if entry[0] == RELATIVE_TO:
            rel = calc(entry[3], data, known_points)
            if rel:
                return (rel[0] + entry[1], rel[1] + entry[2])
        if entry[0] == ABSOLUTE:
            return (entry[1], entry[2])
        if entry[0] == IN_BETWEEN:
            a = calc(entry[1], data, known_points)
            b = calc(entry[2], data, known_points)
            if a and b:
                return ((a[0] + b[0]) // 2, (a[1] + b[1]) // 2)


def build(data, axis):
    eqs = []
    syms = {}

    def _symbol_(name):
        if name not in syms:
            syms[name] = sp.Symbol(name)
        return syms[name]

    # build up that delicious sympy bundle of equations
    for name, entries in data.items():
        for e in entries:

            if e[0] == RELATIVE_TO:
                eq = _symbol_(name) - _symbol_(e[3]) - e[1 + axis]
            elif e[0] == ABSOLUTE:
                eq = _symbol_(name) - e[1 + axis]
            elif e[0] == IN_BETWEEN:
                eq = 2 * _symbol_(name) - _symbol_(e[1]) - _symbol_(e[2])

            eq = sp.sympify(eq)

            if eq.free_symbols:
                eqs.append(eq)

    return eqs, syms


def go_sympy_go(data):
    ans = []
    for axis in [0, 1]:  # one coordinate at a time, I guess
        eqs, syms = build(data, axis)
        sol = sp.linsolve(eqs, list(syms.values()))
        values = dict(zip(syms.values(), next(iter(sol))))
        ans.append(values[syms["X"]])
    return tuple(ans)


data = parse()

print("part 1:", calc("SHOVEL", data, []), "part 2:", go_sympy_go(data))
