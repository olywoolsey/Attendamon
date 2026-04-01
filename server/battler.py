import random
from typing import List, Tuple

class Attendamon:

    def __init__(self, id: int, attack: int,
                 defense: int, speed: int, health: int):
        self.id = id
        self.attack = attack
        self.defense = defense
        self.speed = speed
        self.health = health
        self.current_health = health
        self.alive = True
        self.rank = 0


def assign_random_attendamon_pairs(
    attendamons: List[Attendamon]
) -> List[Tuple[Attendamon, Attendamon]]:

    alive_attendamons = [att for att in attendamons if att.alive]

    if not alive_attendamons:
        return []

    # Create a shallow copy and shuffle it to ensure random pairing
    shuffled_attendamons = list(alive_attendamons)
    random.shuffle(shuffled_attendamons)

    pairs = []
    num_attendamons = len(shuffled_attendamons)

    # Iterate through the shuffled list, taking two at a time
    for i in range(0, num_attendamons, 2):
        if i + 1 < num_attendamons:
            # If there's a next element, form a pair
            pairs.append((shuffled_attendamons[i], shuffled_attendamons[i+1]))

    return pairs

def attack(a: Attendamon, b: Attendamon, rank) -> bool:
    damage = a.attack - b.defense 
    if damage <= 0:
        damage = 1
    b.current_health -= damage

    if b.current_health <= 0:
        b.alive = False
        b.rank = rank


def fight(pair: Tuple[Attendamon, Attendamon], rank):
    first = pair[0] if pair[0].speed > pair[1].speed else pair[1]
    second = pair[1] if pair[0].speed > pair[1].speed else pair[0]

    while first.alive and second.alive:
        attack(first, second, rank)
        attack(second, first, rank)
    

def attendmons_alive(attendmons):
    alive_count = 0
    for a in attendmons:
        if a.alive:
            alive_count += 1

    return alive_count >= 1
        

#Given a list of User ID's, battle those users Attendmon
def battle(attendamons):
    #initialise battle attendmons
    battle_attendmons = []
    for a in attendamons:
        new = Attendamon(a["user_id"], a["attack"], a["defence"], a["speed"], a["health"])
        battle_attendmons.append(new)

    rank = len(battle_attendmons)
    while attendmons_alive(battle_attendmons):
        pairs = assign_random_attendamon_pairs(battle_attendmons)
        for pair in pairs:
            fight(pair, rank)
            rank-=1
        for a in battle_attendmons:
            a.current_health = a.health
    
    sorted_attendamons = sorted(battle_attendmons, key=lambda att: att.rank)
    ranked_ids = [att.id for att in sorted_attendamons]

    return ranked_ids

