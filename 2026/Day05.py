import sys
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

reached: set[int] = {0}
for _ in range(3):
    for n in reached.copy():
        for b in buttons:
            reached.add(press(n, b))
print(f"Part 1: {sum(reached)}")

presses = 0
while presses != len(reached):
    presses = len(reached)
    for n in reached.copy():
        for b in buttons:
            if (x := press(n, b)) <= 9999:
                reached.add(x)
print(f"Part 2: {sum(reached)}")