from sys import argv
from collections import namedtuple as nt
from operator import sub, mul

Op = nt('Op', ['name', 'args'])

def parse_arg(arg):
    try:
        return int(arg)
    except ValueError:
        return arg

def parse_op(line: str) -> Op:
    tokens = line.strip().split()
    return Op(tokens[0], [parse_arg(arg) for arg in tokens[1:]])

regs = {}
pc = 0

def lookup(arg):
    if isinstance(arg, int):
        return arg
    if arg not in regs:
        regs[arg] = 0
    return regs[arg]

def run_op(op: Op) -> int:
    global regs, pc
    if op.name == 'jnz':
        if lookup(op.args[0]) != 0:
            pc += lookup(op.args[1])
        else:
            pc += 1
    else:
        if op.name == 'set':
            regs[op.args[0]] = lookup(op.args[1])
        elif op.name == 'sub':
            regs[op.args[0]] = sub(*map(lookup, op.args))
        elif op.name == 'mul':
            regs[op.args[0]] = mul(*map(lookup, op.args))
        pc += 1
    return int(op.name == 'mul')

def run(ops: list[Op]):
    num_muls = 0
    while pc < len(ops):
        num_muls += run_op(ops[pc])
    return num_muls

ops = [parse_op(line.strip()) for line in open(argv[1]).readlines()]
print(run(ops))

def num_primes(start, end, inc):
    h = 0
    for i in range(start, end+1, inc):
        for c in range(2, i):
            if i % c == 0:
                h += 1
                break
    return h

start = ops[0][1][1]
start *= ops[4][1][1]
start += -ops[5][1][1]
end = start + -ops[7][1][1]
inc = -ops[-2][1][1]
print(num_primes(start, end, inc))
