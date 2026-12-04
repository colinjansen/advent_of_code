from computer import Computer

with open("2019/_input/day19.txt") as f:
    program = f.readline().strip()

computer = Computer(program)


def probe(x, y):
    computer.reset()
    computer.set_input((x, y))
    return computer.go()


def part1(n=50):
    return sum([probe(x, y) for x in range(n) for y in range(50)])


def part2(size=100):
    size = 100 - 1  # edge length minus the current space
    x, y = 0, size  # set to minimum possible
    while True:
        while not probe(x, y):
            x += 1
        if probe(x + size, y - size):
            return 10_000 * x + (y - size)
        y += 1


print("part 1:", part1(), "part 2:", part2())
