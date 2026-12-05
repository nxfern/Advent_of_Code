import sys
from collections import deque
from typing import Callable

OPS: dict[str, Callable[[int, str], int]] = {
    "*": lambda x, y: x * int(y),
    "/": lambda x, y: x // int(y),
    "o": lambda x, _: int(oct(x)[2:]),
    "b": lambda x, _: int(str(x)[:-1]) if str(x)[:-1] else 0
}

def press(lcd: int, b: str) -> int:
    if b[0] in OPS:
        return OPS[b[0]](lcd, b[1:])
    elif "->" in b:
        x, y = b.split("->")
        return int(str(lcd).replace(x, y))
    return int(str(lcd) + b)

with open(sys.argv[1]) as f:
    buttons = [b.strip("[]") for b in f.read().split()]

reached = {0: 0}    # nums seen, button presses required
queue = deque(reached.items())
while queue:
    n, p = queue.popleft()
    for b in buttons:
        if (r := press(n, b)) <= 9999 and r not in reached:
            reached[r] = p + 1
            queue.append((r, p + 1))

print(f"Part 1: {sum(k for k, v in reached.items() if v <= 3)}")
print(f"Part 2: {sum(reached.keys())}")