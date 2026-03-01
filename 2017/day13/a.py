from sys import argv

layers = [tuple(map(int, line.strip().split(': '))) for line in open(argv[1]).readlines()]
d = {pos: (depth, list(range(depth)) + list(range(depth - 2, 0, -1))) for pos, depth in layers}

def trace(delay: int = 0) -> int:
    severity = 0
    for time in range(max(d.keys()) + 1):
        if time in d:
            depth, period = d[time]
            true_time = delay + time
            if period[true_time % len(period)] == 0:
                severity += true_time * depth
                if delay:
                    return True
    return severity

print(trace())

def find() -> int:
    delay = 1
    while True:
        if not trace(delay):
            return delay
        delay += 1

print(find())
