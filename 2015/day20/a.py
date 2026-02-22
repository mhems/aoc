from math import sqrt, prod
from itertools import product
from functools import cache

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

@cache
def prime_factorization(n: int) -> {int: int}:
    factors = {}
    for prime in primes:
        if prime * prime > n:
            break
        amt = 0
        quot = n
        while quot % prime == 0:
            amt += 1
            quot //= prime
        if amt > 0:
            factors[prime] = amt
            if quot != 1:
                factors.update(prime_factorization(quot))
            break
    if len(factors) == 0:
        factors[n] = 1
    return factors

@cache
def p(base: int, exp: int) -> int:
    return sum(base**i for i in range(exp+1))

@cache
def sum_of_factors(n: int):
    pf = prime_factorization(n)
    return prod(p(b, e) for b, e in pf.items())

n = int(open('input.txt').read().strip())
root = int(sqrt(n))
primes = primes_up_to(root)

def part1() -> int:
    i = 1
    while True:
        if sum_of_factors(i) >= n//10:
            return i
        i += 1

def integer_factorization(n: int) -> [int]:
    pf = prime_factorization(n)
    powers = [[base ** e for e in range(exp+1)] for base, exp in pf.items()]
    return set(prod(combo) for combo in product(*powers))

def sum_of_contributing_factors(n: int, delta: int) -> int:
    factors = integer_factorization(n)
    return sum(factor for factor in factors if (factor * delta) >= n)

def part2() -> int:
    i = 1
    while True:
        if sum_of_contributing_factors(i, 50) >= n//11:
            return i
        i += 1

print(part1())
print(part2())
