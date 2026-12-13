from sys import argv
from collections import namedtuple
from tqdm import tqdm

Instruction = namedtuple('Instruction', 'X add condition')
Condition = namedtuple('Condition', 'gt value')

def parse_instruction(line: str) -> Instruction:
    tokens = line.split()
    op = tokens[3] == '+'
    return Instruction(int(tokens[4]) if op else int(tokens[2]), op,
                       Condition(tokens[7] == '>', int(tokens[8])) if len(tokens) > 5 else None)

def execute(program: list[Instruction], initial: int = 2026, pc: int = 0) -> int:
    acc = initial
    for instruction in program[pc:]:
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
    candidates = {target}
    def invert(instruction: Instruction, output: int) -> int:
        if instruction.add:
            return output - instruction.X
        else:
            return instruction.X - output
    for i, instruction in enumerate(reversed(program)):
        if instruction.condition is None:
            candidates = {invert(instruction, candidate) for candidate in candidates}
        else:
            new_candidates = set()
            satisfies = (lambda x : x > instruction.condition.value) if instruction.condition.gt else (lambda x: x < instruction.condition.value) 
            for candidate in candidates:
                input = invert(instruction, candidate)
                if satisfies(input):
                    new_candidates.add(input)
                if not satisfies(candidate):
                    new_candidates.add(candidate)
            candidates = new_candidates
        print(sorted(candidates))
        #print(len(candidates), 'candidates,', i+1, 'instructions reversed', flush=True)
    return len(candidates)

program = [parse_instruction(line.strip()) for line in open(argv[1]).readlines()]
print(execute(program))
print(num_inputs(program))