T = {}
B = {}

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
    cu = int(u not in B or B[u] in ['-', 'J', 'L', '#'])
    mu = int(u in B and B[u] in ['|', 'F', '7'])
    cr = int(r not in B or B[r] in ['|', 'F', 'L', '#'])
    mr = int(r in B and B[r] in ['-', 'J', '7'])
    cd = int(d not in B or B[d] in ['-', 'F', '7', '#'])
    md = int(d in B and B[d] in ['|', 'J', 'L'])
    cl = int(l not in B or B[l] in ['|', 'J', '7', '#'])
    ml = int(l in B and B[l] in ['-', 'F', 'L'])
    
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
            char = B[pos]

            if char != '.':
                continue

            r = check(pos)
            if r:
                T[pos] = r
                B[pos] = r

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
    for (r,c), char in B.items():
        f = 1 + r + c*1000
        if char not in ['.', '#']:
            cost += f * C[char]
    return cost

print(cost())