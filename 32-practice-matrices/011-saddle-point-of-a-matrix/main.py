def saddle_points(m):
    points = []
    for r, row in enumerate(m):
        low = min(row)
        for c, v in enumerate(row):
            if v == low and v == max(m[i][c] for i in range(len(m))):
                points.append((r, c, v))
    return points

print(saddle_points([[9, 8, 7], [5, 3, 2], [6, 6, 7]]))
