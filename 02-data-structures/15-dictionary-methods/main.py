d = {"a": 1, "b": 2, "c": 3}
print(list(d.keys()), list(d.values()), list(d.items()))
print(d.get("z", 0), d.setdefault("d", 4), d)
d.update({"a": 100, "e": 5})
print(d)
print(d.pop("b"), d)
print(d.pop("zzz", "no such key"))
print({"x": 1} | {"y": 2})
copy = d.copy()
copy["a"] = 0
print(d["a"], copy["a"])
d.clear()
print(d)
