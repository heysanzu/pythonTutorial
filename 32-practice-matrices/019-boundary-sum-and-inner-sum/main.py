m = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]]
inner = sum(v for r in m[1:-1] for v in r[1:-1])
total = sum(map(sum, m))
print("border:", total - inner, "inside:", inner)
