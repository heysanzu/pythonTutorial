from itertools import product

sizes = ["S", "M", "L"]
colours = ["red", "blue"]
print([f"{s}-{c}" for s, c in product(sizes, colours)])
