from sys import argv

def score(n: int) -> (str, int):
    scores = [3, 7]
    posA, posB = 0, 1
    seq = [int(c) for c in str(n)]
    last = seq[-1]
    amount = len(seq)
    s1 = -amount
    s2 = s1 - 1
    index = None
    while True:
        currentA, currentB = scores[posA], scores[posB]
        sum = currentA + currentB
        if sum >= 10:
            scores.append(1)
            scores.append(sum - 10)
        else:
            scores.append(sum)
        L = len(scores)
        posA = (posA + 1 + currentA) % L
        posB = (posB + 1 + currentB) % L

        if scores[-1] == last and scores[s1:] == seq:
            index = L + s1
            break
        elif scores[-2] == last and scores[s2:-1] == seq:
            index = L + s2
            break
    return int(''.join(map(str, scores[n:n+10]))), index

print(score(int(open(argv[1]).read().strip())))
