from collections import defaultdict

words = ["python", "is", "easy", "and", "fun", "to", "learn"]

print({w: len(w) for w in words})

by_length = defaultdict(list)
for w in words:
    by_length[len(w)].append(w)
print(dict(sorted(by_length.items())))
