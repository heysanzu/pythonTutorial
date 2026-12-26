from itertools import product

codes = ["".join(p) for p in product("ab1", repeat=3)]
print(len(codes), codes[:10])
