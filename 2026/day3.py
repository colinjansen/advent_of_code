def get_trees():
    trees = set()
    with open("2026/_input/day3.txt") as f:
        for r, line in enumerate(f.read().splitlines()):
            for c, char in enumerate(line):
                if char == "#":
                    trees.add((r, c))
    return trees


def count_squares(T, allow_diagonal=False):
    trees = list(T)
    squares = set()
    for i in range(len(trees) - 1):
        for j in range(i + 1, len(trees)):

            a = trees[i]
            b = trees[j]

            dx = b[0] - a[0]
            dy = b[1] - a[1]

            if not allow_diagonal and dy != 0:
                continue

            for s in (1, -1):

                c = (a[0] - s * dy, a[1] + s * dx)
                d = (b[0] - s * dy, b[1] + s * dx)

                if c in T and d in T:
                    squares.add(tuple(sorted((a, b, c, d))))

    return len(squares)


trees = get_trees()

print("part 1:", count_squares(trees), "part 2:", count_squares(trees, True))
