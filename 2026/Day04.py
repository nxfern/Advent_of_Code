import sys

with open(sys.argv[1]) as f:
    barcodes = f.read().splitlines()

def reprint(bar: str) -> int:   # solution credited to JWinslow23 on reddit
    for l in range(1, len(bar)+1):
        if all(len(set(bar[c::l]) - {"?"}) <= 1 for c in range(l)):
            return l
    return 0

print(f"Part 1: {sum(reprint(bar) for bar in barcodes)}")
print(f"Part 2: {reprint("".join(barcodes))}")