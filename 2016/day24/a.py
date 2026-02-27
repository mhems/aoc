from sys import argv
from itertools import combinations, permutations
from collections import deque, defaultdict

def parse_grid(lines: list[str]) -> dict[str, tuple[int, int]]:
    vs = {}
    for y, line in enumerate(lines):
        for x, cell in enumerate(line.strip()):
            if ord('0') <= ord(cell) <= ord('9'):
                vs[cell] = (y, x)
    return vs

def neighbors(grid: list[str], pos: tuple[int, int]) -> list[tuple[int, int]]:
    y, x = pos
    return [(y, x) for y, x in ((y, x - 1), (y, x + 1), (y - 1, x), (y + 1, x))
            if 0 <= y < len(grid) and 0 <= x < len(grid[0]) and grid[y][x] != '#']

def bfs(grid: list[str], start: tuple[int, int], end: tuple[int, int]) -> int:
    q = deque([(0, start)])
    visited = set()
    while q:
        dist, cur = q.popleft()
        if cur == end:
            return dist
        for n in neighbors(grid, cur):
            if n not in visited:
                visited.add(n)
                q.append((dist + 1, n))

def make_compressed_graph(lines: list[str], nodes: dict[str, tuple[int, int]]) -> dict[str, dict[str, int]]:
    g = defaultdict(dict)
    for u, v in combinations(nodes.keys(), 2):
        w = bfs(lines, nodes[u], nodes[v])
        g[u][v] = w
        g[v][u] = w
    return g

def tsp(g: dict[str, dict[str, int]], perms: list[str]) -> int:
    return min(sum(g[perm[i]][perm[i+1]] for i in range(len(perm)-1)) for perm in perms)

lines = open(argv[1]).readlines()
nodes = parse_grid(lines)
G = make_compressed_graph(lines, nodes)
print(tsp(G, permutations(G.keys())))
print(tsp(G, ['0' + ''.join(perm) + '0' for perm in permutations(G.keys() - {'0'})]))
