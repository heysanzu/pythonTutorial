import random

random.seed(2026)
print(random.randint(1, 100), round(random.random(), 4), round(random.uniform(5, 10), 3))
print(random.choice("abcdef"), random.sample(range(50), 4), random.choices("HT", k=6))
deck = list(range(1, 6))
random.shuffle(deck)
print(deck)
