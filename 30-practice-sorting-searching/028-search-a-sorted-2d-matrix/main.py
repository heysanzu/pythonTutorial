def search_matrix(matrix, target):
    r, c = 0, len(matrix[0]) - 1
    while r < len(matrix) and c >= 0:
        if matrix[r][c] == target:
            return (r, c)
        if matrix[r][c] > target:
            c -= 1
        else:
            r += 1
    return None

m = [[1, 4, 7, 11], [2, 5, 8, 12], [3, 6, 9, 16], [10, 13, 14, 17]]
print(search_matrix(m, 9), search_matrix(m, 15))
