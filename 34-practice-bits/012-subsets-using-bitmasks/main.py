items = ["a", "b", "c"]
for mask in range(1 << len(items)):
    print(f"{mask:03b}", [items[i] for i in range(len(items)) if mask >> i & 1])
