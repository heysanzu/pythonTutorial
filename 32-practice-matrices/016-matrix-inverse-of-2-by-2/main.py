def inverse(m):
    (a, b), (c, d) = m
    det = a * d - b * c
    if det == 0:
        raise ValueError("matrix is not invertible")
    return [[d / det, -b / det], [-c / det, a / det]]

print(inverse([[4, 7], [2, 6]]))
