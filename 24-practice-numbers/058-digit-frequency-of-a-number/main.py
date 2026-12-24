from collections import Counter

n = 1223334444555556
counts = Counter(str(n))
for digit in sorted(counts):
    print(digit, counts[digit])
