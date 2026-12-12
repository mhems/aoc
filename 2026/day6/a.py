from sys import argv
from collections import defaultdict, deque
from typing import Iterable

def build_graph(filename: str) -> dict[int, set[int]]:
    graph = defaultdict(set)
    for line in open(filename).readlines():
        k, v = line.strip().split('-')
        k, v = int(k), set(map(int, v.split(',')))
        graph[k].update(v)
        for e in v:
            graph[e].add(k)
    return graph

def bfs(graph: dict[int, set[int]], start: int, end: int) -> Iterable[int]:
    visited = set()
    queue = deque([(start, 0, [start])])
    while queue:
        v, amt, path = queue.popleft()
        if v == end:
            return path
        for adj in graph[v]:
            if adj not in visited:
                visited.add(adj)
                queue.append((adj, amt + 1, list(path) + [adj]))

def build_grid(graph: dict[int, set[int]]) -> list[list[int]]:
    corners = [k for k, v in graph.items() if len(v) == 2]
    p1 = bfs(graph, corners[0], end=corners[1])
    p2 = bfs(graph, corners[0], end=corners[2])
    l = min(len(p1), len(p2))
    grid = [[0 for _ in range(l)] for _ in range(l)]
    def set_vertical_line(index: int, nums: Iterable[int]):
        for i, e in enumerate(nums):
            grid[i][index] = e
    if len(p1) == len(p2):
        grid[0] = p1
        grid[-1] = bfs(graph, corners[2], corners[3])
        set_vertical_line(0, p2)
        set_vertical_line(-1, bfs(graph, corners[1], corners[3]))
    elif len(p1) < len(p2):
        grid[0] = p1
        grid[-1] = bfs(graph, corners[3], corners[2])
        set_vertical_line(0, bfs(graph, corners[0], corners[3]))
        set_vertical_line(-1, bfs(graph, corners[1], corners[2]))
    else:
        grid[0] = p2
        grid[-1] = bfs(graph, corners[3], corners[1])
        set_vertical_line(0, bfs(graph, corners[0], corners[3]))
        set_vertical_line(-1, bfs(graph, corners[2], corners[1]))
    for i in range(1, l-1):
        grid[i] = bfs(graph, grid[i][0], grid[i][-1])
    return grid

def find_in_grid(grid: list[list[int]], v: int) -> tuple[int, int]:
    for y, row in enumerate(grid):
        for x, cell in enumerate(row):
            if cell == v:
                return x, y

def orient_point(refs: list[tuple[int, int]], point: tuple[int, int]) -> tuple[int, int]:
    anchors = [(47, 30), (29, 59), (56, 35)]
    def compute_translation(us: Iterable[int], vs: Iterable[int]) -> int|None:
        deltas = tuple(u - v for u, v in zip(us, vs))
        return deltas[0] if deltas[0] == deltas[1] and deltas[0] == deltas[2] else None
    def split(ps: list[tuple[int, int]]) -> tuple[list[int], list[int]]:
        return tuple(map(list, zip(*ps)))
    def mul(vs: list[int], c: int) -> list[int]:
        return [v * c for v in vs]
    ref_xs, ref_ys = split(refs)
    anchor_xs, anchor_ys = split(anchors)
    for fx in (1, -1):
        tx = compute_translation(anchor_ys, mul(ref_xs, fx))
        if tx is not None:
            for fy in (1, -1):
                ty = compute_translation(anchor_xs, mul(ref_ys, fy))
                if ty is not None:
                    return fx * point[1] + tx, fy * point[0] + ty
    for fx in (1, -1):
        tx = compute_translation(anchor_xs, mul(ref_xs, fx))
        if tx is not None:
            for fy in (1, -1):
                ty = compute_translation(anchor_ys, mul(ref_ys, fy))
                if ty is not None:
                    return fx * point[0] + tx, fy * point[1] + ty
    raise ValueError('no orientation found')

graph = build_graph(argv[1])
grid = build_grid(graph)
print(grid[len(grid)//2][len(grid)//2])
print(orient_point([find_in_grid(grid, i) for i in (1, 2, 3)], find_in_grid(grid, 2026)))
