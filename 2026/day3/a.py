from sys import argv
from itertools import product, combinations
from collections import defaultdict
from tqdm import tqdm

grid = [list(line.strip()) for line in open(argv[1]).readlines()]
trees = {(i, j) for i, j in product(range(len(grid)), repeat=2) if grid[i][j] == '#'}

count = 0
for r1 in range(len(grid)-1):
    for c1 in range(len(grid)):
        if (r1, c1) in trees:
            for c2 in range(c1+1, len(grid)):
                if (r1, c2) in trees:
                    l = c2-c1
                    if (r1+l, c1) in trees and (r1+l, c2) in trees:
                        count += 1
print(count)

sort = lambda a, b: (a, b) if a < b else (b, a)

slopes = defaultdict(set)
for t1, t2 in combinations(trees, 2):
    p = sort(t1, t2)
    dy, dx = (a-b for a, b in zip(*p))
    if dy and dx:
        slopes[(dy, dx)].add(p)

to_remove = [k for k, v in slopes.items() if len(v) < 2]
for k in to_remove:
    pass #slopes.pop(k)

for (dy, dx), pairs in tqdm(slopes.items()):
    for (a1, a2), (a3, a4) in combinations(pairs, 2):
        perp_pairs = slopes.get((-dx, dy), [])
        if sort(a1, a3) in perp_pairs and sort(a2, a4) in perp_pairs:
            count += 1

print(count)