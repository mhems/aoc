from sys import argv
from typing import Set

def make_grid(lines: list[str]) -> tuple[Set[tuple[int, int]], int, int]:
    lit = set()
    for y, row in enumerate(lines):
        for x, cell in enumerate(row):
            if cell == '#':
                lit.add((y, x))
    return lit, len(lines), len(lines[0])

def get_light_locations(algorithm: str) -> Set[int]:
    return set(i for i, ch in enumerate(algorithm) if ch == '#')

deltas = [(1, 1), (1, 0), (1, -1), (0, 1), (0, 0), (0, -1), (-1, 1), (-1, 0), (-1, -1)]
def kernel(H: int, W: int, d: int, pos: tuple[int, int], image: Set[tuple[int, int]], default_value: bool) -> int:
    value = 0
    for i, (dy, dx) in enumerate(deltas):
        y = pos[0] + dy
        x = pos[1] + dx
        value |= int((y, x) in image if -d <= y < H+d and -d <= x < W+d else default_value) << i
    return value

def convolve(H: int, W: int, i: int,
             image: Set[tuple[int, int]], lights: Set[int],
             default_value: bool) -> Set[tuple[int, int]]:
    new_image = set()
    for y in range(-i-1, H + i + 2):
        for x in range(-i-1, W + i + 2):
            if kernel(H, W, i, (y, x), image, default_value) in lights:
                new_image.add((y, x))
    return new_image

def cycle(H: int, W: int, image: Set[tuple[int, int]], lights: Set[int], n: int = 2) -> int:
    default_value = False
    for i in range(n):
        image = convolve(H, W, i, image, lights, default_value)
        if 0 in lights:
            default_value = not default_value
    return len(image)

algorithm, image = open(argv[1]).read().split('\n\n')
image, H, W = make_grid(image.strip().split('\n'))
lights = get_light_locations(''.join(algorithm.strip().split('\n')))
print(cycle(H, W, image, lights))
print(cycle(H, W, image, lights, 50))
