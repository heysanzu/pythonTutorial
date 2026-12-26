import random
from collections import Counter

random.seed(42)
rolls = Counter(random.randint(1, 6) + random.randint(1, 6) for _ in range(6000))

for total in range(2, 13):
    print(f"{total:>2} {'#' * (rolls[total] // 20)} {rolls[total]}")
