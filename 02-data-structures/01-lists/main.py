colours = ["red", "green", "blue"]
print(colours, len(colours), type(colours).__name__)
print(colours[0], colours[2])

colours[1] = "yellow"
print(colours)

mixed = [10, "apple", 3.5, True, [1, 2]]
print(mixed)
print(list("abc"), list(range(5)), [0] * 4)
print("red" in colours, "pink" in colours)
