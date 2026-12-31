items = ["a", "b"]
items.append("c")
print(items)
items.insert(0, "start")
print(items)
items.extend(["x", "y"])
print(items)
items += ["z"]
print(items)

nested = [1, 2]
nested.append([3, 4])
print(nested, len(nested))
nested = [1, 2]
nested.extend([3, 4])
print(nested, len(nested))

print(["a"].append("b"))
