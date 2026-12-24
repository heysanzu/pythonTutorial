from collections import Counter

votes = ["ana", "raj", "ana", "lee", "raj", "ana", "lee", "ana"]
tally = Counter(votes)
print(tally)
print("winner:", tally.most_common(1)[0])
