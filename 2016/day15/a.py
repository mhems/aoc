from sys import argv

def parse_line(line: str):
    tokens = line.strip().split()
    return tuple(map(int, (tokens[3], tokens[-1][:-1])))

def find(discs) -> int:
    x = 0
    while True:
        if all((x + i + 1 + disc[1]) % disc[0] == 0 for i, disc in enumerate(discs)):
            return x
        x += 1

discs = [parse_line(line.strip()) for line in open(argv[1]).readlines()]
print(find(discs))
print(find(discs + [(11, 0)]))
