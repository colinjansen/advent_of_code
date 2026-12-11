T = {}
B = {}

def get(p):
    return T[p] if p in T else B[p]

with open("2026/_input/day9.txt") as f:
    data = [d.strip() for d in f]
    for r, row in enumerate(data):
        for c, char in enumerate(row):
            B[(r, c)] = char
    f.close()
width = len(data[0])
height = len(data)

def check(p):
    u = (p[0]-1,p[1])
    r = (p[0],p[1]+1)
    d = (p[0]+1,p[1])
    l = (p[0],p[1]-1)
    cu = int(u not in B or get(u) in ['-', 'J', 'L', '#'])
    mu = int(u in B and get(u) in ['|', 'F', '7'])
    cr = int(r not in B or get(r) in ['|', 'F', 'L', '#'])
    mr = int(r in B and get(r) in ['-', 'J', '7'])
    cd = int(d not in B or get(d) in ['-', 'F', '7', '#'])
    md = int(d in B and get(d) in ['|', 'J', 'L'])
    cl = int(l not in B or get(l) in ['|', 'J', '7', '#'])
    ml = int(l in B and get(l) in ['-', 'F', 'L'])
    
    c = [cu, cr, cd, cl]
    m = [mu, mr, md, ml]

    if c == [1, 0, 0, 1] or m == [0, 1, 1, 0]:
        return 'F'
    if c == [1, 1, 0, 0] or m == [0, 0, 1, 1]:
        return '7'
    if c == [0, 1, 1, 0] or m == [1, 0, 0, 1]:
        return 'J'
    if c == [0, 0, 1, 1] or m == [1, 1, 0, 0]:
        return 'L'
    if c == [0, 1, 0, 1] or m == [1, 0, 1, 0]:
        return '|'
    if c == [1, 0, 1, 0] or m == [0, 1, 0, 1]:
        return '-'
    return False

while True:

    count = len(T)

    for _r in range(height):
        for _c in range(width):
            pos = (_r, _c)
            char = T[pos] if pos in T else B[pos]

            if char != '.':
                continue

            if r:= check(pos):
                T[pos] = r

    if count == len(T):
        break

def cost():
    C = {}
    C['|'] = 2
    C['-'] = 3 
    C['F'] =  5
    C['7'] = 7
    C['L'] = 11
    C['J'] = 13
    cost = 0
    for key in B:
        char = T[key] if key in T else B[key]
        if char not in ['.', '#']:
            r, c = key
            f = 1 + r + c*1000
            cost += f * C[char]
    return cost

print(cost())
