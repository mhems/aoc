from sys import argv

step_size = int(open(argv[1]).read().strip())

def part1(n: int) -> int:
    buffer = [0]
    pos = 0
    for i in range(1, n + 1):
        pos = (pos + step_size) % len(buffer)
        pos += 1
        buffer.insert(pos, i)
    return buffer[pos + 1]

print(part1(2017))

def part2(n: int) -> int:
    buf = None
    pos = 0
    for i in range(1, n + 1):
        pos = (pos + step_size) % i
        pos += 1
        if pos == 1:
            buf = i
    return buf

print(part2(50000000))
