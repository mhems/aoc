from sys import argv

def on1(grid: [[bool]], y: int, x: int):
    grid[y][x] = True
    
def off1(grid: [[bool]], y: int, x: int):
    grid[y][x] = False
    
def toggle1(grid: [[bool]], y: int, x: int):
    grid[y][x] = not grid[y][x]

def on2(grid: [[int]], y: int, x: int):
    grid[y][x] += 1
    
def off2(grid: [[int]], y: int, x: int):
    if grid[y][x] > 0:
        grid[y][x] -= 1
    
def toggle2(grid: [[int]], y: int, x: int):
    grid[y][x] += 2

def parse_step(line: str) -> tuple:
    tokens = line.strip().split()
    def parse_pos(text: str) -> (int, int):
        return tuple(map(int, text.split(',')))
    if tokens[0] == 'turn':
        func = (on1, on2) if tokens[1] == 'on' else (off1, off2)
        c1 = parse_pos(tokens[2])
        c2 = parse_pos(tokens[4])
    else:
        func = toggle1, toggle2
        c1 = parse_pos(tokens[1])
        c2 = parse_pos(tokens[3])
    return c1, c2, func

def apply_step(grid: [[bool]], p1: (int, int), p2: (int, int), func):
    for x in range(p1[0], p2[0] + 1):
        for y in range(p1[1], p2[1] + 1):
            func(grid, y, x)

def total(grid: [[bool]]) -> int:
    return sum(sum(int(cell) for cell in row) for row in grid)

grid1 = [[False] * 1000 for _ in range(1000)]
grid2 = [[False] * 1000 for _ in range(1000)]
steps = [parse_step(line) for line in open(argv[1]).readlines()]

for p1, p2, (f1, f2) in steps:
    apply_step(grid1, p1, p2, f1)
    apply_step(grid2, p1, p2, f2)

print(total(grid1))
print(total(grid2))
