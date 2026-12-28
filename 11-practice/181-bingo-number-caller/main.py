import random

random.seed(75)
numbers = [(letter, n) for letter, start in zip("BINGO", range(1, 76, 15)) for n in range(start, start + 15)]
random.shuffle(numbers)
print(" ".join(f"{l}{n}" for l, n in numbers[:12]))
