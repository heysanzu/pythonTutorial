from collections import Counter

a = {"apples": 3, "pears": 2}
b = {"pears": 5, "kiwis": 1}
print(dict(Counter(a) + Counter(b)))
