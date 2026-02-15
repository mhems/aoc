from sys import argv
from itertools import cycle, islice

def add(p1: (int, int), p2: (int, int)) -> (int, int):
    return tuple(a + b for a, b in zip(p1, p2))

def generate(start: (int, int), delta: (int, int), n: int):
    pos = start
    for _ in range(n):
        yield pos
        pos = add(pos, delta)

class Rock:
    def __init__(self, shape):
        self.is_uniform = isinstance(shape, tuple)
        if self.is_uniform:
            self.width, self.height = shape
            self.shape = [[True] * self.width for _ in range(self.height)]
        else:
            self.shape = shape
            self.width = len(shape[0])
            self.height = len(shape)
    def edge(self, pos: (int, int), dir: int) -> [(int, int)]:
        if dir == 0: # left
            if self.is_uniform:
                return [add(p, (0, 0)) for p in generate(pos, (1, 0), self.height)]
            elif self.shape[1][0]: # +
                return [add(pos, (0, 1)), add(pos, (1, 0)), add(pos, (2, 1))]
            return [add(pos, (0, 2)), add(pos, (1, 2)), add(pos, (2, 0))] # L
        elif dir == 1: # right
            if self.is_uniform or not self.shape[1][0]:
                return [add(p, (0, self.width - 1)) for p in generate(pos, (1, 0), self.height)]
            return [add(pos, (0, 1)), add(pos, (1, 2)), add(pos, (2, 1))] # +
        else: # down
            if self.is_uniform or not self.shape[1][0]:
                return [add(p, (self.height - 1, 0)) for p in generate(pos, (0, 1), self.width)]
            return [add(pos, (1, 0)), add(pos, (2, 1)), add(pos, (1, 2))] # +
    def move(self, chamber: [[bool]], pos: (int, int), dir: int) -> (int, int):
        deltas = [(0, -1), (0, 1), (1, 0)]
        ps = [add(p, deltas[dir]) for p in self.edge(pos, dir)]
        if any(not (0 <= x < len(chamber[0])) for _, x in ps):
            return pos
        if any(not (0 <= y < len(chamber)) for y, _ in ps):
            return pos
        return add(pos, deltas[dir]) if all(not chamber[p[0]][p[1]] for p in ps) else pos

peaks = None

def make_profile() -> (int):
    lowest = max(peaks)
    return tuple(lowest - e for e in peaks)

def solidify(chamber: [[bool]], rock: Rock, pos: (int, int)):
    global peaks
    for y in range(rock.height):
        for x in range(rock.width):
            if rock.shape[y][x]:
                new_y = pos[0] + y
                new_x = pos[1] + x
                chamber[new_y][new_x] |= True
                cur = peaks[new_x]
                if cur is None:
                    peaks[new_x] = new_y
                else:
                    peaks[new_x] = min(cur, new_y)

def fall(rocks: [Rock], jets: [bool], n: int):
    global peaks
    chamber = [[False] * 7 for _ in range(n * max(rock.height for rock in rocks))]
    peaks = [len(chamber)] * 7
    y = len(chamber)
    jet_itr = cycle(enumerate(jets))
    J = len(jets)
    seen = {}
    loop_start, loop_width, height_diff = None, None, None
    begin, end = None, None
    num_itrs = 1000000000000
    
    for rock_index, rock in enumerate(islice(cycle(rocks), n)):
        pos = (y - rock.height - 3, 2)
        while True:
            jet_index, j = next(jet_itr)
            new_pos = rock.move(chamber, pos, int(j))
            pos = new_pos
            new_pos = rock.move(chamber, pos, 2)
            if new_pos == pos:
                solidify(chamber, rock, pos)
                y = min(y, new_pos[0])
                break
            pos = new_pos

        height = len(chamber) - y
        profile = make_profile()
        state = (rock_index % 5, jet_index % J, profile)
        last = seen.get(state)
        if last is not None and loop_start is None:
            itr, old_height = last
            loop_width = rock_index - itr
            height_diff = height - old_height
            loop_start = rock_index
            part2 = height
        else:
            seen[state] = rock_index, height
            
        if loop_width is not None and rock_index > loop_start and (rock_index - loop_start) % loop_width == 0:
            left = num_itrs - loop_start
            begin = height
            end = rock_index + (left % loop_width)
            part2 += (left // loop_width) * height_diff

        if rock_index == end:
            part2 += height - begin
            print(part2 - 1)
            break
        
        #print()
        #print_chamber(chamber)
        #print('-' * 40)
        
        if rock_index == 2021:
            print(len(chamber) - y)

def print_chamber(chamber: [[bool]]):
    for i, row in enumerate(chamber):
        if True in row:
            break
    for j in range(i, len(chamber)):
        print(''.join('#' if cell else '.' for cell in chamber[j]) + f' {j}')
    print()

rocks = [Rock((4, 1)),
         Rock([[False, True, False],
               [True,  True, True],
               [False, True, False]]),
         Rock([[False, False, True],
               [False, False, True],
               [True,  True,  True]]),
         Rock((1, 4)),
         Rock((2, 2))]
pushes = [l == '>' for l in open(argv[1]).read().strip()]
fall(rocks, pushes, 2022 * 5)
