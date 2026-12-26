from collections import Counter

data = [1, 2, 3, 2, 4, 5, 1, 6, 2]

print([n for n, c in Counter(data).items() if c > 1])

seen, duplicates = set(), set()
for n in data:
    if n in seen:
        duplicates.add(n)
    seen.add(n)
print(sorted(duplicates))
