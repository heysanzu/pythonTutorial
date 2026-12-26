from itertools import islice, pairwise

print(list(pairwise([1, 4, 9, 16, 25])))
print([b - a for a, b in pairwise([1, 4, 9, 16, 25])])

def batched(iterable, n):
    it = iter(iterable)
    while batch := tuple(islice(it, n)):
        yield batch

print(list(batched(range(10), 4)))
