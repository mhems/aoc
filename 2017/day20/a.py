from sys import argv
import numpy as np
from itertools import combinations
from typing import Set
from math import sqrt

def parse(line: str) -> tuple[np.array, np.array, np.array]:
    def parse_triple(text: str) -> np.array:
        return np.array(list(map(int, text[3:-1].split(','))), dtype=np.int32)
    tokens = line.strip().split(', ')
    return parse_triple(tokens[0]), parse_triple(tokens[1]), parse_triple(tokens[2])

def argmin(particles: list[tuple[int, tuple[np.array, np.array, np.array]]]) -> int:
    return sorted(particles, key = lambda e: tuple(np.linalg.norm(e[1][i]) for i in (2, 1, 0)))[0][0]

def num_remaining(particles: list[tuple[np.array, np.array, np.array]]) -> int:
    def safe_divide(num, denom) -> Set[int]:
        if num % denom == 0:
            quotient = num // denom
            return {int(quotient)} if quotient > 0 else set()
        return set()
    def solve_for_t(dx, dv, da, dim: int) -> Set[int]:
        A = da[dim]/2
        B = dv[dim] + A
        C = dx[dim]
        det = B*B - 4*A*C
        if det < 0:
            return set()
        if da[dim] == 0:
            if dv[dim] == 0:
                return set()
            return safe_divide(-dx[dim], dv[dim])
        (num1, num2), denom = (-B + i * sqrt(det) for i in (-1, 1)), da[dim]
        return safe_divide(num1, denom) | safe_divide(num2, denom)
    def validate(dx, dv, da, ts) -> Set[int]:
        answer = set()
        for t in ts:
            if t < 0:
                continue
            vs = [float(dx[dim] + (dv[dim] + da[dim]/2)*t + da[dim]*t*t/2) for dim in (0, 1, 2)]
            if all(v == 0 for v in vs):
                answer.add(t)
        return answer
    collisions = set()
    for (i, p1), (j, p2) in combinations(particles, 2):
        dx, dv, da = [p1[i] - p2[i] for i in range(3)]
        ts  = solve_for_t(dx, dv, da, 0)
        ts |= solve_for_t(dx, dv, da, 1)
        ts |= solve_for_t(dx, dv, da, 2)
        if ts:
            for _ in validate(dx, dv, da, ts):
                collisions.update((i, j))
    return len(particles) - len(collisions)

particles = [(i, parse(line.strip())) for i, line in enumerate(open(argv[1]).readlines())]
print(argmin(particles))
print(num_remaining(particles))
