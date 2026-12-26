pairs = [("ana", 88), ("raj", 72), ("lee", 95), ("mia", 72)]
print(sorted(pairs, key=lambda p: p[1]))
print(sorted(pairs, key=lambda p: (-p[1], p[0])))
