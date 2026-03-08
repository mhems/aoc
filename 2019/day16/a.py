import sys

mod = lambda n: abs(n) % 10

def phase(digits):
    n = len(digits)
    result = [0] * n
    mid = n//2
    result[0] = digits[0]
    running = digits[0]
    for i in range(1, mid):
        running -= digits[i-1]
        running += digits[i+i-1] + digits[i+i]
        result[i] = running
    running -= digits[mid-1]
    running += digits[-1]
    result[mid] = running % 10
    offset = mid
    for i in range(mid + 1, n):
        running -= digits[offset]
        offset += 1
        result[i] = running % 10
    start = 2
    row = 0
    while start < n:
        factor = -1
        i = start
        stride = row + 1
        while i < n:
            result[row] += factor * sum(digits[i:i+stride])
            i += 2 * stride
            factor *= -1
        result[row] = mod(result[row])
        start += 3
        row += 1
    assert row < mid
    for i in range(row, mid):
        result[i] = mod(result[i])
    return result

def phases(seed):
    signal = seed
    for _ in range(100):
        signal = phase(signal)
    return signal[:8]

def phases2(seed, repeat=10000):
    offset = int(''.join(map(str, seed[:7])))
    signal = (seed * repeat)[offset:]
    for _ in range(100):
        for i in range(len(signal) - 2, -1, -1):
            signal[i] = (signal[i] + signal[i+1]) % 10
    return ''.join(map(str, signal[:8]))

numbers = [list(map(int, line.strip())) for line in open(sys.argv[1]).readlines()]
for num in numbers:
    print(''.join(map(str, phases(num))))
    print(''.join(map(str, phases2(num))))
