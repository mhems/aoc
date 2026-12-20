from sys import argv
from collections import namedtuple

Instruction = namedtuple('Instruction', 'X add condition')
Condition = namedtuple('Condition', 'gt value')

def parse_instruction(line: str) -> Instruction:
    tokens = line.split()
    op = tokens[3] == '+'
    return Instruction(int(tokens[4]) if op else int(tokens[2]), op,
                       Condition(tokens[7] == '>', int(tokens[8])) if len(tokens) > 5 else None)

def execute(program: list[Instruction], initial: int = 2026) -> int:
    acc = initial
    for instruction in program:
        if instruction.condition is not None:
            if instruction.condition.gt:
                if acc <= instruction.condition.value:
                    continue
            elif acc >= instruction.condition.value:
                continue
        if instruction.add:
            acc += instruction.X
        else:
            acc = instruction.X - acc
    return acc

def num_inputs(program: list[Instruction], target: int = 2026) -> int:
    candidates = {(target, target + 1)}
    def invert(X: int, add: bool, pair: list[int]) -> tuple[int, int]:
        if add:
            return pair[0] - X, pair[1] - X
        return X - pair[1] + 1, X - pair[0] + 1
    for instruction in reversed(program):
        if instruction.condition is None:
            candidates = set(invert(instruction.X, instruction.add, pair) for pair in candidates)
        else:
            new_candidates = set()
            for pair in candidates:
                lo, hi = invert(instruction.X, instruction.add, pair)
                if instruction.condition.gt:
                    a = (pair[0], min(instruction.condition.value + 1, pair[1]))
                    b = (max(instruction.condition.value + 1, lo), hi)
                else:
                    a = (lo, min(instruction.condition.value, hi))
                    b = (max(instruction.condition.value, pair[0]), pair[1])
                a_valid = a[0] < a[1]
                b_valid = b[0] < b[1]
                if a_valid and b_valid:
                    if a[1] == b[0] or b[1] == a[0]:
                        c = (min(a[0], b[0]), max(a[1], b[1]))
                        new_candidates.add(c)
                        continue
                    else:
                        c = (max(a[0], b[0]), min(a[1], b[1]))
                        if c[0] < c[1]:
                            new_candidates.add(c)
                            continue
                if a_valid:
                    new_candidates.add(a)
                if b_valid:
                    new_candidates.add(b)
            candidates = new_candidates
    return sum(hi - lo for lo, hi in candidates)

program = [parse_instruction(line.strip()) for line in open(argv[1]).readlines()]
print(execute(program))
print(num_inputs(program))
