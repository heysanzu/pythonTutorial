text = "programming is fun and rewarding"
counts = dict.fromkeys("aeiou", 0)
for ch in text:
    if ch in counts:
        counts[ch] += 1
print(counts)
