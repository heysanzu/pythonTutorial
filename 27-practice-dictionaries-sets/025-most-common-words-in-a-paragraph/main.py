import re
from collections import Counter

text = "It was the best of times, it was the worst of times, it was the age of wisdom."
words = re.findall(r"[a-z']+", text.lower())
print(Counter(words).most_common(4))
