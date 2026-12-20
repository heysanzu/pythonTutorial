import re
from collections import Counter

text = """Python is easy to learn. Python is powerful, and learning Python is fun.
Practice every day and Python will feel easy."""

words = re.findall(r"[a-z']+", text.lower())
counts = Counter(words)

for word, count in counts.most_common(5):
    print(f"{word:<10}{'#' * count} {count}")

print("unique words:", len(counts))
