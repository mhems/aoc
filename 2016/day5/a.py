from sys import argv
from hashlib import md5

def crack(door: str) -> (str, str):
    part1 = ''
    part2 = [None] * 8
    i = 0
    while len(part1) != 8 or any(e == None for e in part2):
        s = bytes(door + str(i), 'utf-8')
        m = md5()
        m.update(s)
        hash = m.hexdigest()
        if hash.startswith('00000'):
            if len(part1) < 8:
                part1 += hash[5]
            pos = int(hash[5], 16)
            if pos < 8 and part2[pos] is None:
                part2[pos] = hash[6]
        i += 1
    return part1, ''.join(part2)

door = open(argv[1]).read().strip()
print('\n'.join(crack(door)))
