m = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]]
for r, row in enumerate(m):
    print([v if r in (0, len(m) - 1) or c in (0, len(row) - 1) else " " for c, v in enumerate(row)])
