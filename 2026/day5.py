from collections import deque


def op(n, v):
    if n == 0:  # [*5]
        return v * 5
    if n == 1:  # [6]
        return 6 if v == 0 else (v * 10) + 6
    if n == 2:  # [0->9]
        return int(str(v).replace("0", "9"))
    if n == 3:  # [/3]
        return v // 3
    if n == 4:  # [1->9]
        return int(str(v).replace("1", "9"))
    if n == 5:  # [bksp]
        return int(str(v)[:-1] or "0")
    if n == 6:  # [oct]
        return int(str(oct(v))[2:])
    if n == 7:  # [*6]
        return v * 6
    if n == 8:  # [7]
        return 7 if v == 0 else (v * 10) + 7
    raise ValueError("unknown op type", n)


def go(constraint):
    Q = deque({(0, 0)})
    V = set()
    while Q:
        v, c = Q.popleft()
        if v in V or constraint(v, c):
            continue
        V.add(v)
        for i in range(9):
            Q.append((op(i, v), c + 1))
    return sum(V)


print("part 1:", go(lambda v, c: c > 3), "part 2:", go(lambda v, c: len(str(v)) > 4))
