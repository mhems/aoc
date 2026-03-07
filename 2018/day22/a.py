from sys import argv
from heapq import heappush, heappop

def make_cave(X: int, Y: int, depth: int, target: (int, int)) -> [[int]]:
    indices = [[None] * (X+1) for _ in range(Y+1)]
    levels = [[None] * (X+1) for _ in range(Y+1)]
    types = [[None] * (X+1) for _ in range(Y+1)]
    indices[0][0] = 0
    levels[0][0] = depth % 20183
    for x in range(1, X+1):
        indices[0][x] = x * 16807
        levels[0][x] = (indices[0][x] + depth) % 20183
    for y in range(1, Y+1):
        indices[y][0] = y * 48271
        levels[y][0] = (indices[y][0] + depth) % 20183
    for y in range(1, Y+1):
        for x in range(1, X+1):
            if (y, x) == target:
                indices[y][x] = 0
            else:
                indices[y][x] = levels[y][x-1] * levels[y-1][x]
            levels[y][x] = (indices[y][x] + depth) % 20183
    for y in range(Y+1):
        for x in range(X+1):
            types[y][x] = levels[y][x] % 3
    return types

def risk_level(cave: [[int]], target: (int, int)) -> int:
    return sum(sum(cell for x, cell in enumerate(row) if x <= target[1])
               for y, row in enumerate(cave) if y <= target[0])

def neighbors(pos: (int, int), width: int, height: int) -> [(int, int)]:
    ps = [(pos[0] + dy, pos[1] + dx) for dy, dx in [(-1, 0), (0, 1), (1, 0), (0, -1)]]
    return [(y, x) for y, x in ps if 0 <= x < width and 0 <= y < height]

def find(cave: [[str]], end: (int, int)) -> int:
    q = []
    X, Y = len(cave[0]), len(cave)
    heappush(q, (0, 0, (0, 0), 1))
    visited = {((0, 0), 1): 0}
    tools = (1, 2, 0)
    
    def add(state, time: int) -> bool:
        nonlocal visited
        pos, tool = state
        v = visited.get(state)
        if v is None or time < v:
            visited[state] = time
            dist = abs(pos[0] - end[0]) + abs(pos[1] - end[1])
            heappush(q, (time + dist, time, pos, tool))

    while q:
        _, time, pos, tool = heappop(q)
        
        if pos == end and tool == 1:
            return time

        if time > visited[(pos, tool)]:
            continue

        for n in neighbors(pos, X, Y):
            if tool != cave[n[0]][n[1]]:
                add((n, tool), time + 1)
                
        for candidate in tools:
            if candidate != tool and candidate != cave[pos[0]][pos[1]]:
                add((pos, candidate), time + 7)

lines = open(argv[1]).readlines()
depth = int(lines[0].split()[1])
target = tuple(reversed(list(map(int, lines[1].split()[1].split(',')))))
cave = make_cave(target[1] * 3, target[0] + 20, depth, target)
print(risk_level(cave, target))
print(find(cave, target))
