from collections import Counter

sentence = "peter piper picked a peck of pickled peppers"
counts = Counter(w[0] for w in sentence.split())
print(dict(counts))
