from sys import argv

def num_safe(row: str, n: int) -> int:
    width = len(row)
    traps = {i for i, c in enumerate(row) if c == '^'}
    count = width - len(traps)
    for _ in range(1, n):
        new = set()
        for x in range(width):
            l = x-1 in traps
            c = x in traps
            r = x+1 in traps

            if l and c and not r:
                new.add(x)
            elif c and r and not l:
                new.add(x)
            elif l and not c and not r:
                new.add(x)
            elif r and not c and not l:
                new.add(x)
        count += width - len(new)
        traps = new
    return count

row = open(argv[1]).read().strip()
print(num_safe(row, 40))
print(num_safe(row, 400000))
