import random

def make_card(seed=None):
    rng = random.Random(seed)
    columns = [rng.sample(range(start, start + 15), 5) for start in (1, 16, 31, 46, 61)]
    columns[2][2] = "FREE"
    return list(zip(*columns))

print("  B   I   N   G   O")
for row in make_card(seed=2026):
    print(" ".join(f"{str(cell):>3}" for cell in row))
