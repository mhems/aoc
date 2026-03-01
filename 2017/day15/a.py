from sys import argv
from tqdm import tqdm

seeds = [int(line.strip()) for line in open(argv[1]).readlines()]
factors = [16807, 48271]

def make_generator(seed: int, factor: int, multiple: int = 0):
    cur = seed
    while True:
        cur = (cur * factor) % 0x7fff_ffff
        if not multiple or cur % multiple == 0:
            yield cur & 0xFFFF

def simulate(ga, gb, n: int) -> int:
    match = 0
    for _ in tqdm(range(n)):
        a = next(ga)
        b = next(gb)
        if a == b:
            match += 1
    return match

ga = make_generator(seeds[0], factors[0])
gb = make_generator(seeds[1], factors[1])
print(simulate(ga, gb, 40_000_000))

ga = make_generator(seeds[0], factors[0], 4)
gb = make_generator(seeds[1], factors[1], 8)
print(simulate(ga, gb, 5_000_000))
