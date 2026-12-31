from collections import defaultdict

by_length = defaultdict(list)
for word in ["apple", "kiwi", "fig", "plum", "pear", "grape"]:
    by_length[len(word)].append(word)
print(dict(by_length))

counts = defaultdict(int)
for ch in "mississippi":
    counts[ch] += 1
print(dict(counts))

d = defaultdict(lambda: "n/a")
print(d["missing"], dict(d))
