from sys import argv
from collections import Counter
from functools import reduce
from itertools import batched

barcodes = [line.strip() for line in open(argv[1]).readlines()]

def chunk(s: str, n: int) -> list[str]:
    return [''.join(c) for c in batched(s, n)]

def combine(s1: str, s2: str) -> str|None:
    combo = []
    for c1, c2 in zip(s1, s2 + '?' * (len(s1)-len(s2))):
        if c2 == '?' or c1 == c2:
            combo.append(c1)
        elif c1 == '?':
            combo.append(c2)
        else:
            return None
    return ''.join(combo)

def split(s: str) -> int:
    for i in range(2, len(s)):
        seq = reduce(lambda s1, s2: None if s1 is None or s2 is None else combine(s1, s2), chunk(s, i))
        if seq:
            return len(seq)
    return len(s)

def minimal_fix(barcode: str) -> int:
    barcode = barcode.rstrip('?')
    if len(barcode) == 0:
        return 1
    counter = Counter(barcode)
    if len(counter) == 1 or (len(counter) == 2 and '?' in counter):
        return 1
    return split(barcode)

print(sum(minimal_fix(line.strip()) for line in open(argv[1]).readlines()))
print(minimal_fix(open(argv[1]).read().replace('\n', '')))
