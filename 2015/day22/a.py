
from dataclasses import dataclass, replace
from collections import deque

@dataclass(frozen=True)
class State:
    boss_hp: int
    boss_poison: int = 0
    hero_hp: int = 50
    hero_mana: int = 500
    hero_shield: int = 0
    hero_recharge: int = 0

def generate_transitions(state: State, part2: bool = False):  
    def make_state(mana: int, dmg_to_boss: int, hp: int,
                   poison: bool = False, shield: bool = False, recharge: bool = False) -> State:
        kwargs = {
            'boss_hp': state.boss_hp - dmg_to_boss,
            'boss_poison': max(0, state.boss_poison - 2, 5 * int(poison)),
            'hero_hp': hp,
            'hero_mana': mana,
            'hero_shield': max(0, state.hero_shield - 2, 5 * int(shield)),
            'hero_recharge': max(0, state.hero_recharge - 2, 4 * int(recharge))
        }
        return replace(state, **kwargs)
    
    mana = state.hero_mana
    if state.hero_recharge > 0:
        mana += 101
    extra = 101 if state.hero_recharge >= 1 else 0
    poison_dmg = 3 * min(2, state.boss_poison)
    armor = 7 if state.hero_shield > 0 else 0
    hero_dmg = max(1, dmg - armor)
    hp = state.hero_hp - hero_dmg - int(part2)

    if mana >= 53:
        yield 53, make_state(mana - 53 + extra, 4 + poison_dmg, hp)
    if mana >= 73:
        yield 73, make_state(mana - 73 + extra, 2 + poison_dmg, hp + 2)
    if mana >= 113 and state.hero_shield <= 1:
        yield 113, make_state(mana - 113 + extra, poison_dmg, hp, shield=True)
    if mana >= 173 and state.boss_poison <= 1:
        yield 173, make_state(mana - 173 + extra, poison_dmg + 3, hp, poison=True)
    if mana >= 229 and state.hero_recharge <= 1:
        yield 229, make_state(mana - 229 + 101, poison_dmg, hp, recharge=True)

def find_optimal_strategy(boss_hp: int, part2: bool = False) -> int:
    start = State(boss_hp)
    q = deque([(0, start)])
    while q:
        spent, state = q.popleft()
        if state.boss_hp <= 0:
            return spent
        if state.hero_hp <= 0 or (part2 and state.hero_hp == 1):
            continue
        for cost, other in generate_transitions(state, part2):
            q.append((spent + cost, other))

hp, dmg = [int(line.strip().split()[-1]) for line in open('input.txt').readlines()]
print(find_optimal_strategy(hp))
print(find_optimal_strategy(hp, True))
