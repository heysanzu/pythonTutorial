def mul(a, b):
    return [[sum(x * y for x, y in zip(r, c)) for c in zip(*b)] for r in a]

m = [[4, 7], [2, 6]]
det = 4 * 6 - 7 * 2
inv = [[6 / det, -7 / det], [-2 / det, 4 / det]]
print([[round(v, 6) + 0.0 for v in row] for row in mul(m, inv)])
