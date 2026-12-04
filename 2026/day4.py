def test(i, line):
    p = {}
    for n, c in enumerate(line):
        if c == "?":
            continue
        if n % i in p and p[n % i] != c:
            return False
        p[n % i] = c
    return True


def calc_min_cost(line):
    i = 1
    while not test(i, line):
        i += 1
    return i


with open("2026/_input/day4.txt") as f:
    big_code = ""
    cost = 0
    for line in f:
        line = line.strip()
        cost += calc_min_cost(line)
        big_code += line

    big_code_cost = calc_min_cost(big_code)
    print("part 1:", cost, "part 2:", big_code_cost)
