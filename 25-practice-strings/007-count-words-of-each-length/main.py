from collections import defaultdict

sentence = "the quick brown fox jumps over the lazy dog"
groups = defaultdict(list)
for word in sentence.split():
    groups[len(word)].append(word)
for size in sorted(groups):
    print(size, groups[size])
