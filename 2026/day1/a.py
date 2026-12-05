from collections import Counter
from math import prod
from sys import argv

counter = Counter(map(int, open(argv[1]).readlines()))
print(prod(v for v, _ in counter.most_common(3)))
print(prod(v for v, _ in counter.most_common()[:-4:-1]))
