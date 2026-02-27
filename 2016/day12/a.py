from sys import argv
from collections import namedtuple as nt

Cmd = nt('Cmd', ['op', 'a', 'b'])

def parse_cmd(s: str) -> Cmd:
    tokens = s.split()
    if tokens[0] in ('cpy', 'jnz'):
        try:
            a = int(tokens[1])
        except ValueError:
            a = tokens[1]
        b = int(tokens[2]) if tokens[0] == 'jnz' else tokens[2]
        return Cmd(tokens[0], a, b)
    else:
        return Cmd(tokens[0], tokens[1], None)

cmds = [parse_cmd(line.strip()) for line in open(argv[1]).readlines()]
regs = {'a': 0, 'b': 0, 'c': 0, 'd': 0}
pc = 0

def run_cmd(cmd: Cmd):
    global pc
    val = regs[cmd.a] if isinstance(cmd.a, str) else cmd.a
    if cmd.op == 'jnz':
        if val != 0:
            pc += cmd.b
        else:
            pc += 1
    else:
        if cmd.op == 'inc':
            regs[cmd.a] += 1
        elif cmd.op == 'dec':
            regs[cmd.a] -= 1
        else:
            regs[cmd.b] = val
        pc += 1

def run(cmds):
    while True:
        if pc >= len(cmds):
            break
        run_cmd(cmds[pc])
    return regs['a']

# print(run(cmds))
# regs = {'a': 0, 'b': 0, 'c': 1, 'd': 0}
# pc = 0
# print(run(cmds))

def fib(n):
    a = b = c = 1
    while n:
        c = a
        a += b
        b = c
        n -= 1
    return a

x = cmds[2].a
y = cmds[16].a
z = cmds[17].a
print(fib(x) + y * z)
print(fib(x + cmds[5].a) + y * z)
