def horner(coeffs, x):
    result = 0
    for c in coeffs:
        result = result * x + c
    return result

print(horner([2, -6, 2, -1], 3))
print(horner([1, 0, -4], 2), horner([1, 0, -4], 3))
