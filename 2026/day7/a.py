from sys import argv
from z3 import Real, Solver

def parse_instruction(line: str) -> list:
    tokens = line.split()
    def parse_loc(text: str) -> tuple[int, int]:
        return tuple(map(int, text.split(',')))
    if tokens[2] == 'at':
        return ['abs', tokens[0], *parse_loc(tokens[3])]
    elif tokens[2] == 'between':
        return ['mid', tokens[0], tokens[3], tokens[5]]
    return ['rel', tokens[0], *parse_loc(tokens[2]), tokens[4]]

instructions = [parse_instruction(line.strip()) for line in open(argv[1]).readlines()]
instruction_map = dict((i[1], i) for i in instructions)

def find_loc(node: str = 'SHOVEL') -> tuple[int, int]:
    instruction = instruction_map[node]
    if instruction[0] == 'abs':
        return instruction[2], instruction[3]
    elif instruction[0] == 'mid':
        x1, y1 = find_loc(instruction[2])
        x2, y2 = find_loc(instruction[3])
        return (x1 + x2)//2, (y1 + y2)//2
    else: # rel
        x, y = find_loc(instruction[4])
        return x + instruction[2], y + instruction[3]

def find_x() -> tuple[int, int]:
    vars = {}
    s = Solver()
    def create_var(name: str) -> tuple[Real, Real]:
        var = vars.get(name)
        if var is not None:
            return var
        var = Real(name + '_x'), Real(name + '_y')
        vars[name] = var
        return var
    for i in instructions:
        if i[0] == 'abs':
            x, y = create_var(i[1])
            s.add(x == i[2], y == i[3])
        elif i[0] == 'mid':
            mx, my = create_var(i[1])
            ax, ay = create_var(i[2])
            bx, by = create_var(i[3])
            s.add(mx == (ax + bx)/2, my == (ay + by)/2)
        else: # rel
            x, y = create_var(i[1])
            rx, ry = create_var(i[4])
            s.add(x == rx + i[2], y == ry + i[3])
    s.check()
    x, y = vars['X']
    model = s.model()
    return model[x], model[y]

print(find_loc())
print(find_x())
