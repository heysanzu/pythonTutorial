import random

random.seed(5)
items, tries = [3, 1, 4, 2], 0
while items != sorted(items):
    random.shuffle(items)
    tries += 1
print(items, "after", tries, "shuffles")
