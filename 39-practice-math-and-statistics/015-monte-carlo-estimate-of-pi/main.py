import random

random.seed(10)
for n in (100, 10000, 1000000):
    inside = sum(random.random() ** 2 + random.random() ** 2 <= 1 for _ in range(n))
    print(f"{n:>8} points: {4 * inside / n:.4f}")
