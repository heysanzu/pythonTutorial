import random

random.seed(1)

def play(switch):
    prize, pick = random.randrange(3), random.randrange(3)
    opened = next(d for d in range(3) if d not in (prize, pick))
    if switch:
        pick = next(d for d in range(3) if d not in (pick, opened))
    return pick == prize

n = 20000
print("stay:  ", sum(play(False) for _ in range(n)) / n)
print("switch:", sum(play(True) for _ in range(n)) / n)
