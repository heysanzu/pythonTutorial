from itertools import zip_longest

keys = ["name", "age", "city"]
values = ["Sam", 21, "Patna"]

print(dict(zip(keys, values)))
print(dict(zip(["a", "b", "c"], [1, 2])))
print(dict(zip_longest(["a", "b", "c"], [1, 2], fillvalue=None)))
