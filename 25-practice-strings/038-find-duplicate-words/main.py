from collections import Counter

text = "the cat and the dog and the bird"
counts = Counter(text.split())
print({w: c for w, c in counts.items() if c > 1})
