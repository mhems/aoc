from sys import argv
from typing import Set

def parse() -> Set[tuple[int, int]]:
    points = set()
    for y, line in enumerate(open(argv[1]).readlines()):
        for x, cell in enumerate(line.strip()):
            if cell == '#':
                points.add((y, x))
    return (y//2, x//2), points

dirs = [(-1, 0), (0, 1), (1, 0), (0, -1)]
def add(a: tuple[int, int], b: tuple[int, int]) -> tuple[int, int]:
    return a[0] + b[0], a[1] + b[1]
def turn_left(dir_index: int) -> int:
    return (dir_index - 1) % 4
def turn_right(dir_index: int) -> int:
    return (dir_index + 1) % 4

def simulate1(center: tuple[int, int],
              infections: Set[tuple[int, int]]) -> int:
    pos = center
    dir_index = 0
    infected = 0
    for _ in range(10_000):
        if pos in infections:
            dir_index = turn_right(dir_index)
            infections.remove(pos)
        else:
            dir_index = turn_left(dir_index)
            infections.add(pos)
            infected += 1
        pos = add(pos, dirs[dir_index])
    return infected

def simulate2(center: tuple[int, int],
              infections: Set[tuple[int, int]]) -> int:
    pos = center
    dir_index = 0
    weakened = set()
    flagged = set()
    infected = 0
    for _ in range(10_000_000):
        if pos in weakened:
            weakened.remove(pos)
            infections.add(pos)
            infected += 1
        elif pos in infections:
            dir_index = turn_right(dir_index)
            infections.remove(pos)
            flagged.add(pos)
        elif pos in flagged:
            dir_index = (dir_index + 2) % 4
            flagged.remove(pos)
        else:
            dir_index = turn_left(dir_index)
            weakened.add(pos)
        pos = add(pos, dirs[dir_index])
    return infected

center, infections = parse()
print(simulate1(center, set(infections)))
print(simulate2(center, infections))
