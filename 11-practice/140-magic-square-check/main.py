def is_magic(square):
    n = len(square)
    sums = [sum(row) for row in square]
    sums += [sum(col) for col in zip(*square)]
    sums.append(sum(square[i][i] for i in range(n)))
    sums.append(sum(square[i][n - 1 - i] for i in range(n)))
    return len(set(sums)) == 1

print(is_magic([[2, 7, 6], [9, 5, 1], [4, 3, 8]]))
print(is_magic([[1, 2, 3], [4, 5, 6], [7, 8, 9]]))
