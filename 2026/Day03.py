import sys
from itertools import combinations

with open(sys.argv[1]) as f:
    trees = {(r, c) for r, row in enumerate(f.read().splitlines()) for c, ch in enumerate(row) if ch == "#"}

part1 = part2 = 0
for (r1, c1), (r2, c2) in combinations(trees, 2):
    dr, dc = r2 - r1, c2 - c1
    if (dr + dc) & 1:   # check if dr + dc is odd
        continue
    sr, sc = r1 + r2, c1 + c2
    if ((sr - dc) // 2, (sc + dr) // 2) in trees and ((sr + dc) // 2, (sc - dr) // 2) in trees: # check for opposite corners
        part2 += 1
        part1 += abs(dr) == abs(dc) # increments if also diagonal

print(f"Part 1: {part1 // 2}")
print(f"Part 2: {part2 // 2}")