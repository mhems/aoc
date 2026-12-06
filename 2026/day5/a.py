from sys import argv
from collections import deque

commands = {
    'del': lambda v, _: v // 10,
    'oct': lambda v, _: int(oct(v)[2:]),
    'mul': lambda v, b: v * b[1],
    'div': lambda v, b: v // b[1],
    'lsh': lambda v, b: v * 10 + b[1],
    'set': lambda v, b: int(str(v).replace(b[1], b[2])),
}
one = set(['oct', 'mul', 'div', 'lsh', 'set'])
two_three = set(['del', 'oct', 'mul', 'div', 'lsh', 'set'])
four = set(['del', 'oct', 'mul', 'div', 'set'])

def parse_button(button: str) -> tuple:
    if button[0] == 'b':
        return ('del',)
    if button[0] == 'o':
        return ('oct',)
    if button[0] == '*':
        return ('mul', int(button[1]))
    if button[0] == '/':
        return ('div', int(button[1]))
    if len(button) == 1:
        return ('lsh', int(button[0]))
    return ('set',) + tuple(button.split('->'))

def sum_of_all_possible(buttons: set[tuple]) -> tuple[int, int]:
    nums, nums_in_3 = set([0]), set([0])
    queue = deque((0, 0, button) for button in buttons
                  if button[0] == 'lsh' or (button[0] == 'set' and button[1] == '0'))
    while queue:
        num, amt, button = queue.popleft()
        result = commands[button[0]](num, button)
        if result == 0 or result in nums:
            continue
        if result > 9999:
            continue
        nums.add(result)
        if amt <= 2:
            nums_in_3.add(result)
        types = four if result > 999 else two_three if result > 9 else one
        for button in buttons:
            if button[0] in types:
                queue.append((result, amt + 1, button))
    return sum(nums_in_3), sum(nums)

buttons = set(parse_button(b[1:-1]) for b in open(argv[1]).read().strip().split())
print('\n'.join(map(str, sum_of_all_possible(buttons))))
