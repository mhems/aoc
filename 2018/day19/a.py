from sys import argv
from math import sqrt, prod
from itertools import product

regs = [0] * 6
ops = {
    'addi': lambda a, b: regs[a] + b,
    'addr': lambda a, b: regs[a] + regs[b],
    'muli': lambda a, b: regs[a] * b,
    'mulr': lambda a, b: regs[a] * regs[b],
    'bani': lambda a, b: regs[a] & b,
    'banr': lambda a, b: regs[a] & regs[b],
    'bori': lambda a, b: regs[a] | b,
    'borr': lambda a, b: regs[a] | regs[b],
    'seti': lambda a, _: a,
    'setr': lambda a, _: regs[a],
    'gtir': lambda a, b: int(a > regs[b]),
    'gtri': lambda a, b: int(regs[a] > b),
    'gtrr': lambda a, b: int(regs[a] > regs[b]),
    'eqir': lambda a, b: int(a == regs[b]),
    'eqri': lambda a, b: int(regs[a] == b),
    'eqrr': lambda a, b: int(regs[a] == regs[b]),
}

def parse_command(line: str) -> (str, int, int, int):
    tokens = line.strip().split()
    return tuple([tokens[0]] + list(map(int, tokens[1:])))

def execute(program: [(str, int, int, int)], ip_index: int) -> [int]:
    global regs, ops
    while regs[ip_index] < len(program):
        opcode, a, b, c = program[regs[ip_index]]
        if regs[ip_index] == 1:
            return regs[1]
        regs[c] = ops[opcode](a, b)
        regs[ip_index] += 1
    return regs

lines = open(argv[1]).readlines()
ip = int(lines.pop(0).split()[1])
program = [parse_command(line.strip()) for line in lines]
part1 = execute(program, ip)

regs = [0] * 6
regs[0] = 1
part2 = execute(program, ip)

def primes_up_to(n: int) -> [int]:
    cands = [True] * (n+1)
    cands[0] = False
    cands[1] = False
    primes = []
    for i in range(2, n+1):
        if cands[i]:
            primes.append(i)
            sq = i * i
            if sq <= n:
                for j in range(sq, n+1, i):
                    cands[j] = False
    return primes

def prime_factorization(n: int, primes: [int]) -> {int: int}:
    factors = {}
    for prime in primes:
        if prime * prime > n:
            break
        amt = 0
        while n % prime == 0:
            amt += 1
            n //= prime
        if amt > 0:
            factors[prime] = amt
    factors[n] = 1
    return factors

def sum_of_factors(n: int, primes: [int]):
    pf = prime_factorization(n, primes)
    powers = [[base ** e for e in range(exp + 1)] for base, exp in pf.items()]
    return sum(set(prod(combo) for combo in product(*powers)))

primes = primes_up_to(int(sqrt(part2)))
print(sum_of_factors(part1, primes))
print(sum_of_factors(part2, primes))
