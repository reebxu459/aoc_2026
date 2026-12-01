import math
from collections import Counter

f = open('input.txt').read().strip().splitlines()

def part_1():
    nums = [int(item) for item in f]
    num_count = Counter(nums)
    return math.prod(key for key, cnt in num_count.most_common(3))

def part_2():
    nums = [int(item) for item in f]
    num_count = Counter(nums)
    return math.prod([k for k, v, in sorted(num_count.items(), key=lambda x: x[1])[:3]])

print(part_1())
print(part_2())