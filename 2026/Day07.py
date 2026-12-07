import sys
from z3 import Solver, Real

"""
Credit for this solution goes to 0xdf. I had originally solved part 1 using a DFS algorithm however
I was unable to find a way to get part 2 to work efficiently. I ended up using z3 for both after
watching a youtube video from 0xdf. If you haven't heard of him then give him a follow!
"""
s = Solver()
with open(sys.argv[1]) as f:
    for line in f.read().splitlines():
        parts = line.split()
        if "at" in parts:
            x, y = map(int, parts[-1].split(","))
            s.add(Real(f"{parts[0]}_x") == x, Real(f"{parts[0]}_y") == y)
        elif "from" in parts:
            dx, dy = map(int, parts[2].split(","))
            s.add(Real(f"{parts[0]}_x") == dx + Real(f"{parts[-1]}_x"),
                  Real(f"{parts[0]}_y") == dy + Real(f"{parts[-1]}_y"))
        else:
            s.add(Real(f"{parts[0]}_x") == (Real(f"{parts[3]}_x") + Real(f"{parts[-1]}_x")) / 2,
                  Real(f"{parts[0]}_y") == (Real(f"{parts[3]}_y") + Real(f"{parts[-1]}_y")) / 2,)

s.check()
m = s.model()
print(f"Part 1: {m[Real("SHOVEL_x")], m[Real("SHOVEL_y")]}")
print(f"Part 2: {m[Real("X_x")], m[Real("X_y")]}")