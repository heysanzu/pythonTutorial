from collections import Counter

a = Counter("aabbbc")
b = Counter("abbd")
print(a + b)
print(a - b)
print(a & b)
print(a | b)
