def part1(x):
    # 1. If x > 100, assign y=20 and z=40
    y = None
    z = None
    if x > 100:
        y = 20
        z = 40
    return y, z

def part2(a):
    # 2. If a < 10, assign b=0 and c=1
    b = None
    c = None
    if a < 10:
        b = 0
        c = 1
    return b, c

def part3(a):
    # 3. If a < 10 assign b=0, otherwise assign b=99
    if a < 10:
        b = 0
    else:
        b = 99
    return b