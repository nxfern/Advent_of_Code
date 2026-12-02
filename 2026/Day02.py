import sys

WP = {c: i for i, c in enumerate("roygbv")}
with open(sys.argv[1]) as f:
    program = f.read()

def travel(prog: str | list[str]) -> int:
    dist = 0
    last = "r"
    for p in prog:
        dist += 6 if p == last else (WP[p] - WP[last]) % 6
        last = p
    return dist

print(f"Part 1: {travel(program)}")
print(f"Part 2: {travel(sorted(program, key=lambda x: 6 if x=="r" else WP[x], reverse=True))}")