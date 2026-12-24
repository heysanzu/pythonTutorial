from collections import defaultdict

by_length = defaultdict(list)
for word in "a quick brown fox jumps over the lazy dog".split():
    by_length[len(word)].append(word)
print(dict(sorted(by_length.items())))
