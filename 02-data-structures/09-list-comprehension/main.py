squares = [n * n for n in range(6)]
evens = [n for n in range(10) if n % 2 == 0]
upper = [w.upper() for w in ["a", "bb", "ccc"]]
lengths = [len(w) for w in ["apple", "kiwi", "fig"]]
print(squares, evens, upper, lengths)

labels = ["even" if n % 2 == 0 else "odd" for n in range(5)]
print(labels)

pairs = [(x, y) for x in range(3) for y in range(3) if x != y]
print(pairs)

matrix = [[1, 2], [3, 4]]
print([[v * 10 for v in row] for row in matrix])
