from sys import argv
from tqdm import tqdm

def play(labels, n: int = 100, part2: bool = False):
    biggest = max(labels)
    N = len(labels)

    next = [0] * (N+1)
    for i in range(len(labels) - 1):
        next[labels[i]] = labels[i+1]
    next[labels[-1]] = labels[0]
    
    cur = labels[0]
    for _ in tqdm(range(n)):
        a = next[cur]
        b = next[a]
        c = next[b]
        d = next[c]

        dest = cur - 1 or biggest
        while dest == a or dest == b or dest == c:
            dest = dest - 1 or biggest
    
        next[cur] = d
        tmp = next[dest]
        next[dest] = a
        next[c] = tmp
        cur = next[cur]
    one = next[1]
    if part2:
        return one * next[one]
    result = []
    cur = one
    while cur != 1:
        result.append(str(cur))
        cur = next[cur]
    return ''.join(result)

labeling = list(int(n) for n in open(argv[1]).read().strip())
print(play(labeling))

labeling.extend(range(max(labeling) + 1, 1_000_001))
print(play(labeling, 10_000_000, True))
