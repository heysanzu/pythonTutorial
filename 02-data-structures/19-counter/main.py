from collections import Counter

counts = Counter("banana")
print(counts, counts["a"], counts["z"])
print(counts.most_common(2))

words = "to be or not to be that is the question".split()
print(Counter(words).most_common(3))
print(Counter("aab") + Counter("abc"))
print(sorted(Counter([1, 1, 2, 3, 3, 3]).elements()))
