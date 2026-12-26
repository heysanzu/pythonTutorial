from collections import Counter

for a, b in (([1, 2, 3], [3, 1, 2]), ([1, 2, 2], [1, 1, 2])):
    print(a, b, Counter(a) == Counter(b), sorted(a) == sorted(b))
