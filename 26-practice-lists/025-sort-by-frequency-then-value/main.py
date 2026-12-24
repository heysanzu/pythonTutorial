from collections import Counter

data = [4, 6, 2, 6, 4, 4, 6, 1]
counts = Counter(data)
print(sorted(data, key=lambda n: (-counts[n], n)))
