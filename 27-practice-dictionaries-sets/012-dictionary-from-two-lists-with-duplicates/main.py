keys = ["fruit", "veg", "fruit", "veg", "fruit"]
values = ["apple", "carrot", "mango", "beet", "kiwi"]
result = {}
for k, v in zip(keys, values):
    result.setdefault(k, []).append(v)
print(result)
