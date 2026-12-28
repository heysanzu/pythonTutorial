import random

jumps = {4: 14, 9: 31, 17: 7, 20: 38, 28: 84, 40: 59, 51: 67, 54: 34, 62: 19, 63: 81, 64: 60, 71: 91, 87: 24, 93: 73, 95: 75, 99: 78}

def play(seed):
    rng = random.Random(seed)
    pos, turns = 0, 0
    while pos < 100:
        pos = min(100, pos + rng.randint(1, 6))
        pos = jumps.get(pos, pos)
        turns += 1
    return turns

games = [play(s) for s in range(1000)]
print("shortest:", min(games), "longest:", max(games), "average:", round(sum(games) / len(games), 1))
