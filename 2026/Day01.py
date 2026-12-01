import sys, math
from collections import Counter

with open(sys.argv[1]) as f:
    ids = Counter(map(int, f.readlines()))

print(f"Part 1: {math.prod([n for n, _ in ids.most_common(3)])}")
print(f"Part 2: {math.prod([n for n, _ in ids.most_common()[:-4:-1]])}")