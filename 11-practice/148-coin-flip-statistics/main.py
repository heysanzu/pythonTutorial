import random

random.seed(7)
heads = 0
for flips in range(1, 100001):
    heads += random.random() < 0.5
    if flips in (10, 100, 1000, 10000, 100000):
        print(f"{flips:>6} flips: {heads / flips:.2%} heads")
