base = {"theme": "light", "size": 12}
extra = {"size": 14, "lang": "en"}
print(base | extra)
base.update(extra)
print(base)
