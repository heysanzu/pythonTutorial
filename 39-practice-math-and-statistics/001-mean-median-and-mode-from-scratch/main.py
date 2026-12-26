from collections import Counter

data = [4, 8, 15, 16, 23, 42, 8, 15, 8]
mean = sum(data) / len(data)
s = sorted(data)
mid = len(s) // 2
median = s[mid] if len(s) % 2 else (s[mid - 1] + s[mid]) / 2
counts = Counter(data)
top = max(counts.values())
print(round(mean, 3), median, sorted(k for k, v in counts.items() if v == top))
