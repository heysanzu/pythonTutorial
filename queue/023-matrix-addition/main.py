def add_matrices(a, b):
    return [[x + y for x, y in zip(row_a, row_b)] for row_a, row_b in zip(a, b)]

def show(matrix):
    for row in matrix:
        print(" ".join(f"{value:>3}" for value in row))

a = [[1, 2, 3], [4, 5, 6]]
b = [[7, 8, 9], [1, 2, 3]]
show(add_matrices(a, b))
