matrix = [[1, 2, 3], [4, 5, 6]]

print([list(col) for col in zip(*matrix)])

manual = [[matrix[r][c] for r in range(len(matrix))] for c in range(len(matrix[0]))]
print(manual)

square = [[1, 2], [3, 4]]
print([list(col) for col in zip(*square)])
