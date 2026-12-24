from collections import defaultdict

counts = defaultdict(int)
for ch in "abracadabra":
    counts[ch] += 1
print(dict(counts))
