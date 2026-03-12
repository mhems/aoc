from sys import argv

def play_game(nums: list[int], n: int) -> int:
    last_seen = [-1] * n
    N = len(nums) - 1
    for i in range(N):
        last_seen[nums[i]] = i
    last = nums[-1]
    for turn in range(N, n - 1):
        prev = last_seen[last]
        last_seen[last] = turn
        last = 0 if prev == -1 else turn - prev
    return last

nums = [list(map(int, line.strip().split(','))) for line in open(argv[1]).readlines()]
for seq in nums:
    print(play_game(seq, 2020))
    print(play_game(seq, 30_000_000))
