from sys import argv
from itertools import product
from collections import Counter

colors = 'roygbv'
ds = {c: i for i, c in enumerate(colors)}
f = lambda x: 6 if x == 0 else 6 + x if x < 0 else x
ps = {(a, b): f(ds[b] - ds[a]) for a, b in product(colors, repeat=2)}

def execute(program, initial, pred, adder) -> int:
    dist = initial
    pos = 0
    for char in program:
        if pred(char):
            d = ps[(colors[pos], char)]
            dist += adder(d, char)
            pos = (pos + d) % 6
    return dist

program = open(argv[1]).read().strip()
print(execute(program, 0, lambda _: True, lambda d, _: d))
counter = Counter(program)
print(execute('vbgyo', 6 * counter['r'], lambda c: c in counter, lambda d, c: 6 * (counter[c]-1) + d))
