from collections import Counter

text = "mississippi river"
counts = Counter(ch for ch in text if ch.isalpha())

for letter, count in sorted(counts.items(), key=lambda pair: (-pair[1], pair[0])):
    print(f"{letter} {'#' * count} {count}")
