from sys import argv
from collections import namedtuple as nt, deque
from itertools import combinations

Component = nt('Component', ['chemical', 'chip'])
State = nt('State', ['elev', 'pairs'])

def parse_line(line: str) -> list[Component]:
    rest = ' '.join(line.strip().split()[4:])[:-1]
    tokens = rest.split(', ')
    if len(tokens) > 1:
        tokens[-1] = tokens[-1][4:]
    def parse_component(text: [str]) -> Component:
        tokens = text.split()
        chip = tokens[-1] == 'microchip'
        chemical = tokens[1].split('-')[0] if chip else tokens[1]
        return Component(chemical, chip)
    return [parse_component(token) for token in tokens]

def make_state(factory: list[list[Component]]) -> State:
    chips = {}
    gens = {}
    for i, floor in enumerate(factory):
        for component in floor: 
            if component.chip:
                chips[component.chemical] = i
            else:
                gens[component.chemical] = i
    return State(0, tuple(sorted((chip_floor, gens[chip]) for chip, chip_floor in chips.items())))

def adjacent_states(state: State):
    chips_on_floor = {i for i, (chip, _) in enumerate(state.pairs) if chip == state.elev}
    gens_on_floor = {i for i, (_, gen) in enumerate(state.pairs) if gen == state.elev}
    def replace(*args):
        cs = list(state.pairs)
        for i, c, g in args:
            cs[i] = (c if c is not None else state.pairs[i][0]), (g if g is not None else state.pairs[i][1])
        return tuple(sorted(cs))
    def valid(pairs) -> bool:
        for floor in range(4):
            if any(g == floor for _, g in pairs):
                for c, g in pairs:
                    if c == floor and g != floor:
                        return False
        return True
    def generate_choices(delta: int):
        next_floor = state.elev + delta
        choices = []
        for c1, c2 in combinations(chips_on_floor, 2):
            choices.append(replace((c1, next_floor, None), (c2, next_floor, None)))
        for g1, g2 in combinations(gens_on_floor, 2):
            choices.append(replace((g1, None, next_floor), (g2, None, next_floor)))
        for chip in chips_on_floor:
            choices.append(replace((chip, next_floor, None)))
            if chip in gens_on_floor:
                choices.append(replace((chip, next_floor, next_floor)))
            for gen in gens_on_floor:
                if gen != chip:
                    choices.append(replace((chip, next_floor, None), (gen, None, next_floor)))
        for gen in gens_on_floor:
            choices.append(replace((gen, None, next_floor)))
        for choice in choices:
            if valid(choice):
                yield State(next_floor, choice)
    if state.elev < 3:
        yield from generate_choices(1)
    if state.elev > 0 and any(c < state.elev or g < state.elev for c, g in state.pairs):
        yield from generate_choices(-1)

def bfs(state: State) -> int:
    q = deque([(state, 0)])
    visited = {state}
    while q:
        state, cnt = q.popleft()
        if state.elev == 3 and all(pair == (3, 3) for pair in state.pairs):
            return cnt
        for n in adjacent_states(state):
            if n not in visited:
                visited.add(n)
                q.append((n, cnt + 1))

floors = [parse_line(line.strip()) for line in open(argv[1]).readlines()[:-1]]
state = make_state(floors)
print(bfs(state), flush=True)
state = State(0, ((0, 0), (0, 0)) + state.pairs)
print(bfs(state))
