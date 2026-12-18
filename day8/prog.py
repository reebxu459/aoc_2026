import math
from collections import Counter

f = open('input.txt').read().strip().splitlines()

SEED = f[0].split()[-1]
START = int(f[1].split()[-1])
LENGTH = int(f[2].split()[-1])


def part_1():
    n = 1
    s = SEED[:]
    while len(s) < START + LENGTH:
        substr = s[n-1:2*n-1]
        s += substr[::-1]
        n += 1
    return s[START-1:START+LENGTH-1]


def part_2():
    pass

print(part_1())
print(part_2())


