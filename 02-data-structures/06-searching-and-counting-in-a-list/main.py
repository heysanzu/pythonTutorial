items = [4, 8, 15, 16, 23, 42, 8]
print(15 in items, 99 in items)
print(items.index(8), items.index(8, 2))
print(items.count(8), items.count(5))
print(len(items), min(items), max(items), sum(items))

if 99 in items:
    print(items.index(99))
else:
    print("99 is not in the list")

positions = [i for i, n in enumerate(items) if n == 8]
print(positions)
