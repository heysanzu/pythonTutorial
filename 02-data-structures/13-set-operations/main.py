a = {1, 2, 3, 4, 5}
b = {4, 5, 6, 7}
print("union:       ", sorted(a.union(b)))
print("intersection:", sorted(a & b))
print("difference:  ", sorted(a - b))
print("symmetric:   ", sorted(a ^ b))
print({1, 2} <= a, a >= {1, 2}, a.isdisjoint({9, 10}))

python = {"Ana", "Raj", "Lee"}
maths = {"Raj", "Mia"}
print("both courses:", python & maths)
print("only python:", python - maths)
