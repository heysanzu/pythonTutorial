from collections import Counter

text = "abracadabra"
size = 3
counts = Counter(text[i:i + size] for i in range(len(text) - size + 1))
print(counts.most_common(4))
