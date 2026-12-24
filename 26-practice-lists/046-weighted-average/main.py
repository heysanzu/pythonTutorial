scores = [80, 90, 70]
weights = [0.5, 0.3, 0.2]
print(round(sum(s * w for s, w in zip(scores, weights)) / sum(weights), 2))
