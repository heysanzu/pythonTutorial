from collections import Counter

a = {"apples": 3, "pears": 2}
b = {"pears": 5, "kiwis": 4}

print(a | b)
print({**a, **b})
print(dict(Counter(a) + Counter(b)))

merged = a.copy()
for key, value in b.items():
    merged[key] = merged.get(key, 0) + value
print(merged)
