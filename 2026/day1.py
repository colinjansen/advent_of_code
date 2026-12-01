import operator
from collections import Counter
from functools import reduce

with open("../_input/day1.txt", "r") as f:
    buffer = [int(l.strip()) for l in f]

c = Counter(buffer)

part1 = reduce(operator.mul, [e[0] for e in c.most_common(3)], 1)
part2 = reduce(operator.mul, [e[0] for e in c.most_common()[-3:]], 1)

print("part 1:", part1, "part 2:", part2)
