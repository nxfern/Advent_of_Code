import sys
from collections import deque, defaultdict, Counter
from typing import Iterator

def bfs_dist(nodes: dict[int, set[int]], start: int, limit: int|None = None) -> Iterator[tuple[int, int]]:
    queue = deque([(start, 0)])
    visited = {start}
    while queue:
        node, dist = queue.popleft()
        yield node, dist
        if limit is not None and dist >= limit:
            continue    # limit exceeded
        for conn in nodes[node]:
            if conn not in visited:
                visited.add(conn)
                queue.append((conn, dist + 1))

system: defaultdict[int, set[int]] = defaultdict(set)
with open(sys.argv[1]) as f:
    for line in f.read().splitlines():
        node, conns = line.split("-")
        node = int(node)
        for conn in map(int, conns.split(",")):
            system[node].add(conn)
            system[conn].add(node)

size = int(len(system) ** .5)                           # assuming grid is square
corners = {k for k, v in system.items() if len(v) == 2} # corners are only nums with 2 connections
c_dist = size - 1

# Part 1
corner_hits: Counter[int] = Counter()
for corner in corners:
    for node, dist in bfs_dist(system, corner, limit=c_dist):
        if dist == c_dist:
            corner_hits[node] += 1

print(f"Part 1: {corner_hits.most_common(1)[0][0]}")

# Part 2
ANCHORS = {1: (47, 30), 2: (29, 59), 3: (56, 35)}   # hard coding in coordinates and target
TARGET = 2026

# getting all distances from 2 corners
corner_dist1 = dict(bfs_dist(system, next(iter(corners))))                            # arbitrarily selected
corner_dist2 = dict(bfs_dist(system, next(c for c in corners if corner_dist1[c] == size - 1)))  # verifying next corner is not diagonal from first

def local(cd1: dict[int, int], cd2: dict[int, int], n: int) -> tuple[int, int]:
    x = (cd1[n] - cd2[n] + size - 1) // 2
    return (x, cd1[n] - x)   # gives a coord pair for a given ID based on distances from corners

# 8 different orientations listed out
orientations = [(1, 0, 0, 1), (0, -1, 1, 0), (-1, 0, 0, -1), (0, 1, -1, 0),
                (-1, 0, 0, 1), (1, 0, 0, -1), (0, 1, 1 ,0), (0, -1, -1, 0)]

def apply_orient(m: tuple[int, int, int, int], p: tuple[int, int], t: tuple[int, int] = (0, 0)) -> tuple[int, int]:
    a, b, c, d = m
    return (a*p[0] + b*p[1] + t[0], c*p[0] + d*p[1] + t[1])

part2 = (-1, -1)
for m in orientations:
    pr, pc = apply_orient(m, local(corner_dist1, corner_dist2, 1))
    t = (ANCHORS[1][0] - pr, ANCHORS[1][1] - pc)
    if all(apply_orient(m, local(corner_dist1, corner_dist2, k), t) == v for k, v in ANCHORS.items()):
        part2 = apply_orient(m, local(corner_dist1, corner_dist2, TARGET), t)   # if the orientation matches then that's the coord for 2026
        break

print(f"Part 2: {part2}")