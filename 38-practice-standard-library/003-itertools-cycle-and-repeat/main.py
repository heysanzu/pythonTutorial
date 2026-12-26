from itertools import cycle, islice, repeat

print(list(islice(cycle("abc"), 8)))
print(list(repeat("x", 4)))
print(list(map(pow, range(5), repeat(2))))
