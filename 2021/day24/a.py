def parse(lines: list[str]) -> list[tuple[int, int, int]]:
    return [tuple(int(block[i].split()[-1]) for i in (4, 5, 15))
            for block in (lines[i:i+18] for i in range(0, len(lines), 18))]

def optimize(candidates: list[int], adder: int) -> int:
    for j in candidates:
        i = j + adder
        if 1 <= i <= 9:
            return i, j

def solve(constants: list[tuple[int, int, int]]) -> tuple[int, int]:
    stack = []
    maxs, mins = [None] * 14, [None] * 14
    for i, (a, b, c) in enumerate(constants):
        if a == 1:
            stack.append((i, c))
        else:
            j, C = stack.pop()
            maxs[i], maxs[j] = optimize(range(9, 0, -1), b + C)
            mins[i], mins[j] = optimize(range(1, 10),    b + C)
    return tuple(''.join(str(digit) for digit in digits) for digits in (maxs, mins))

constants = parse(open('input.txt').readlines())
print('\n'.join(solve(constants)))
