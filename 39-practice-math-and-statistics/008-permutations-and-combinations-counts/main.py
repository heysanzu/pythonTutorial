import math

for n, r in ((5, 2), (10, 3), (52, 5), (20, 10)):
    print(f"n={n} r={r} permutations={math.perm(n, r)} combinations={math.comb(n, r)}")
