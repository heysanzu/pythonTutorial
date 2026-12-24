from itertools import chain, combinations

def power_set(items):
    return list(chain.from_iterable(combinations(items, r) for r in range(len(items) + 1)))

for subset in power_set([1, 2, 3]):
    print(subset)
