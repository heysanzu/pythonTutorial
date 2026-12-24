a = [1, 3, 5, 7]
b = [2, 4, 6, 8, 10, 12]
from itertools import zip_longest
print([x for pair in zip(a, b) for x in pair])
print([x for pair in zip_longest(a, b) for x in pair if x is not None])
