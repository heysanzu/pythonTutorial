data = {"a": 1, "b": 2, "c": 3, "d": 4}
for key in ("b", "z", "d"):
    data.pop(key, None)
print(data)
