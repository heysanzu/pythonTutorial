def pascal(rows):
    row = [1]
    triangle = []
    for _ in range(rows):
        triangle.append(row)
        row = [a + b for a, b in zip([0] + row, row + [0])]
    return triangle

triangle = pascal(7)
width = len(" ".join(map(str, triangle[-1])))
for row in triangle:
    print(" ".join(map(str, row)).center(width))
