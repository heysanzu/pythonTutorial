from math import prod

data = [2, 4, 8, 16]
harmonic = len(data) / sum(1 / x for x in data)
geometric = prod(data) ** (1 / len(data))
print("arithmetic:", sum(data) / len(data))
print("harmonic:  ", round(harmonic, 4))
print("geometric: ", round(geometric, 4))
