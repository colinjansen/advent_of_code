from computer import Computer


def yieldify(program):
    for c in program.strip() + "\n":
        yield ord(c)


with open("2019/_input/day21.txt") as f:
    program = f.read()
    f.close()

c = Computer(program)

# ###..#.#

gen = yieldify("""
NOT A J
NOT B T
OR T J
NOT C T
OR T J
NOT D T
NOT T T
AND T J
WALK
""")

c.go(
    output_function=lambda v: print(chr(v) if v <= 255 else str(v) + "\n", end=""),
    input_function=lambda: next(gen),
)
