from sys import argv
from collections import deque
from math import lcm
from functools import cache

def find_blizzards(grid: [[str]]) -> {((int, int), (int, int))}:
    blizzards = set()
    deltas = {'>': (0, 1), '<': (0, -1), '^': (-1, 0), 'v': (1, 0)}
    for y, row in enumerate(grid):
        for x, cell in enumerate(row):
            delta = deltas.get(cell, None)
            if delta is not None:
                blizzards.add(((y-1, x-1), delta))
    return blizzards

grid = [list(line.strip()) for line in open(argv[1]).readlines()]
height, width = len(grid), len(grid[0])
period = lcm(width - 2, height - 2)
blizzards = find_blizzards(grid)

@cache
def grid_at(n: int) -> {(int, int)}:
    new_blizzards = set()
    for (y, x), (dy, dx) in blizzards:
        new_blizzards.add(((y + dy * n) % (height - 2),
                           (x + dx * n) % (width  - 2)))
    return new_blizzards

def vacant_neighbors(blizzards: {(int, int)}, pos: (int, int)) -> [(int, int)]:
    y, x = pos
    for dy, dx in [(0, 1), (0, -1), (-1, 0), (1, 0), (0, 0)]:
        sy, sx = y + dy, x + dx
        if (sy - 1, sx - 1) not in blizzards:
            if ((sy, sx) == (0, 1) or
                (sy, sx) == (height-1, width-2) or
                (1 <= sy < height-1 and 1 <= sx < width-1)):
                yield sy, sx

def shortest_path(start: (int, int), end: (int, int), n: int) -> int:
    q = deque([(start, n)])
    visited = {(start, n)}
    while q:
        pos, time = q.popleft()
        if pos == end:
            return time
        for n in vacant_neighbors(grid_at((time + 1) % period), pos):
            if (n, (time + 1) % period) not in visited:
                q.append((n, time + 1))
                visited.add((n, (time + 1) % period))

start = (0, 1)
end = (height - 1, width - 2)
          
a = shortest_path(start, end, 0)
print(a)
b = shortest_path(end, start, a)
c = shortest_path(start, end, b)
print(c)
