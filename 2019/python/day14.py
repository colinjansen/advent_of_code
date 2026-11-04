from collections import defaultdict

recipes = {}
for line in open("../_input/day14.txt"):
    left, right = line.strip().split(" => ")
    qty, name = right.split()
    inputs = [(int(q), n) for q, n in (p.split() for p in left.split(", "))]
    recipes[name] = (int(qty), inputs)

def binary_function_search(t, f):
    l, h = 1, t
    while l < h:
        m = (l + h + 1) // 2
        if f(m) <= t:
            l = m
        else:
            h = m - 1
    return l

def ore_needed(fuel):
    balance = defaultdict(int)
    balance["FUEL"] = -fuel
    while True:
        debts = [c for c, amt in balance.items() if amt < 0 and c != "ORE"]
        if not debts:
            return -balance["ORE"]
        for chem in debts:
            batch, inputs = recipes[chem]
            runs = (-balance[chem] + batch - 1) // batch
            balance[chem] += runs * batch
            for qty, name in inputs:
                balance[name] -= runs * qty

print('part 1: ', ore_needed(1))
print('part 2: ', binary_function_search(1_000_000_000_000, ore_needed))