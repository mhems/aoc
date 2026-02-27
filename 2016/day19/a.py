from sys import argv
from math import log

n = int(open(argv[1]).read().strip())

def elf(n: int) -> int:
    return 1 + 2 * (n - (2 ** int(log(n, 2)))) 

print(elf(n))

def compute(n: int) -> int:
    cube = 3 ** int(log(n, 3))
    if cube == n:
        return n
    if n <= 2 * cube:
        return n - cube
    return cube + 2 * (n - 2 * cube)

print(compute(n))