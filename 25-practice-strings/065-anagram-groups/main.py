from collections import defaultdict

words = ["listen", "silent", "enlist", "google", "gogole", "cat", "act", "tac"]
groups = defaultdict(list)
for w in words:
    groups["".join(sorted(w))].append(w)
for g in groups.values():
    print(g)
