from sys import argv
from collections import deque

def adjacent_positions(pos: (int, int), grid: [[str]]):
    '''return list of adjacent positions in reading order'''
    deltas = [(-1, 0), (0, -1), (0, 1), (1, 0)]
    X, Y = len(grid[0]), len(grid)
    return [(pos[0] + y, pos[1] + x)
            for y, x in deltas
            if 0 <= pos[1] + x < X and 0 <= pos[0] + y < Y]

def adjacent_occupants(pos: (int, int), grid: [[str]]):
    '''return list of adjacent occupants in reading order'''
    positions = adjacent_positions(pos, grid)
    return [grid[p[0]][p[1]] for p in positions]

def adjacent_units(pos: (int, int), grid: [[str]]):
    '''return list of adjacent units in reading order'''
    occupants = adjacent_occupants(pos, grid)
    return filter(lambda occupant: occupant != '#' and occupant is not None, occupants)

def adjacent_vacant_positions(pos: (int, int), grid: [[str]]):
    '''return list of adjacent vacant positions in reading order'''
    positions = adjacent_positions(pos, grid)
    return [pos for pos in positions if grid[pos[0]][pos[1]] is None]

def bfs(start: (int, int), target_positions: (int, int), grid: [[str]]) -> (int, (int, int)):
    q = deque([(start, None, 0)])
    visited = {start}
    best = None
    targets = set()
    while q:
        cur, first, num = q.popleft()
        if cur in target_positions:
            if best is None or best == num:
                best = num
                targets.add((cur, first))
        else:
            for neighbor in adjacent_vacant_positions(cur, grid):
                if neighbor not in visited:
                    visited.add(neighbor)
                    q.append((neighbor, first or neighbor, num + 1))
    return targets

class Unit:
    def __init__(self, pos: (int, int), goblin, damage: int = 3):
        self.pos = pos
        self.hp = 200
        self.goblin = goblin
        self.damage = damage
 
    def clone(self):
        return Unit(self.pos, self.goblin, self.damage)
 
    def __str__(self):
        return ('G' if self.goblin else 'E') + ' at ' + str(self.pos) + ' with HP ' + str(self.hp)
 
    def __repr__(self):
        return str(self)
 
    def select_target(self, grid: [[str]]):
        '''returns in range opponent with lowest HP in reading order, or None'''
        adjacents = [unit for unit in adjacent_units(self.pos, grid) if unit.goblin != self.goblin]
        if len(adjacents) > 0:
            return min(adjacents, key=lambda unit: unit.hp)
        return None

    def identify_targets_in_range(self, grid: [[str]], targets):
        '''returns list of in range positions'''
        in_range = []
        for target in targets:
            if target != self:
                in_range.extend(adjacent_vacant_positions(target.pos, grid))
        return in_range

    def move(self, grid: [[str]], targets) -> bool:
        '''moves one step towards selected target'''
        if len(adjacent_vacant_positions(self.pos, grid)) == 0:
            return False
        target_positions = self.identify_targets_in_range(grid, targets)
        if len(target_positions) == 0:
            return False
        firsts = bfs(self.pos, target_positions, grid)
        if len(firsts) == 0:
            return False
        _, first = min(firsts)
        original_pos = self.pos
        self.pos = first
        grid[original_pos[0]][original_pos[1]] = None
        grid[self.pos[0]][self.pos[1]] = self
        return True

    def attack(self, grid: [[str]], target=None) -> bool:
        '''attack selected target, returning target'''
        if target is None:
            target = self.select_target(grid)
        if target is not None:
            target.hp = max(0, target.hp - self.damage)
        return target

    def take_turn(self, grid: [[str]], targets) -> (bool, bool):
        target = self.select_target(grid)
        if target is not None:
            return False, self.attack(grid, target)
        moved = self.move(grid, targets)
        if moved:
            target = self.attack(grid)
        return moved, target

def parse(lines: [str], damage: int = 3) -> ([Unit], [Unit], [[str]]):
    X = len(lines[0].strip())
    Y = len(lines)
    grid = [list(line.strip()) for line in lines]
    goblins = []
    elves = []
    for y in range(Y):
        for x in range(X):
            cell = grid[y][x]
            if cell == '.':
                grid[y][x] = None
            elif cell != '#':
                goblin = cell == 'G'
                unit = Unit((y, x), goblin, damage if not goblin else 3)
                if goblin:
                    goblins.append(unit)
                else:
                    elves.append(unit)
                grid[y][x] = unit
    return goblins, elves, grid

def print_grid(grid: [[str]]):
    for row in grid:
        for cell in row:
            if cell == '#':
                print('#', end='')
            elif cell is None:
                print(' ', end='')
            else:
                print('G' if cell.goblin else 'E', end='')
        print()

def print_cast(goblins: [Unit], elves: [Unit]):
    for goblin in goblins:
        print(goblin)
    for elf in elves:
        print(elf)

def simulate(goblins: [Unit], elves: [Unit], grid: [[str]], perfect=False) -> int:
    round = 0
    while True:
        units = sorted(goblins + elves, key=lambda unit: unit.pos)
        for unit in units:
            if unit.hp > 0:
                if len(goblins) == 0 or len(elves) == 0:
                    return sum(u.hp for u in goblins + elves) * round
                _, target = unit.take_turn(grid, elves if unit.goblin else goblins)
                if target is not None and target.hp == 0:
                    if target.goblin:
                        goblins.remove(target)
                    else:
                        if perfect:
                            return None
                        elves.remove(target)
                    grid[target.pos[0]][target.pos[1]] = None
        round += 1

def find_min_attack(grid, lower: int = 4, upper: int = 100, last: int|None = None) -> int:
    mid = lower + (upper - lower) // 2
    result = simulate(*clone(grid, mid), True)
    if last is not None and last == result:
        return result
    if result is None:
        return find_min_attack(grid, mid + 1, upper, last)
    return find_min_attack(grid, lower, mid - 1, result)

def clone(grid, damage: int = 3):
    goblins_copy = []
    elves_copy = []
    grid_copy = [list(line) for line in grid]
    for y, line in enumerate(grid):
        for x, cell in enumerate(line):
            if cell != None and cell != '#':
                clone = cell.clone()
                grid_copy[y][x] = clone
                if clone.goblin:
                    goblins_copy.append(clone)
                else:
                    elves_copy.append(clone)
                    clone.damage = damage
    return goblins_copy, elves_copy, grid_copy

lines = tuple(open(argv[1]).readlines())
_, _, grid = parse(lines)
print(simulate(*clone(grid)))
print(find_min_attack(grid))
