total, n = 1, 1
corners = [1]
for ring in range(1, 5):
    step = 2 * ring
    for _ in range(4):
        n += step
        corners.append(n)
print(corners)
print("sum of diagonals for a 9 by 9 spiral:", sum(corners))
