from collections import Counter

def first_unique(text):
    counts = Counter(text)
    for index, char in enumerate(text):
        if counts[char] == 1:
            return char, index
    return None

for word in ("swiss", "level", "programming", "aabb"):
    print(word, first_unique(word))
