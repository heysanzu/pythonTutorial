print("a" in "banana", "z" in "banana", "nan" in "banana")
print(3 in [1, 2, 3], 9 not in [1, 2, 3])
print("name" in {"name": "Sam"}, "Sam" in {"name": "Sam"})

a = [1, 2]
b = [1, 2]
c = a
print(a == b, a is b, a is c)

value = None
print(value is None, value is not None)
