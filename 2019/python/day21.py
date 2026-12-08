from computer import Computer

with open("2019/_input/day21.txt") as f:
    program = f.read()
    f.close()

c = Computer(program)

