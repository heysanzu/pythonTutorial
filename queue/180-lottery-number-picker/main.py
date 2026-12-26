import random

random.seed(2026)
for ticket in range(1, 5):
    print(ticket, sorted(random.sample(range(1, 50), 6)))
