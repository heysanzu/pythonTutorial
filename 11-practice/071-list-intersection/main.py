a = [1, 2, 3, 4, 5, 6]
b = [4, 5, 6, 7, 8]

print(sorted(set(a) & set(b)))
print(sorted(set(a) - set(b)))
print(sorted(set(a) | set(b)))
print(sorted(set(a) ^ set(b)))
print([x for x in a if x in b])
