class Matrix:
    def __init__(self, rows): self.rows = rows
    def __add__(self, o): return Matrix([[a + b for a, b in zip(r, s)] for r, s in zip(self.rows, o.rows)])
    def __matmul__(self, o): return Matrix([[sum(x * y for x, y in zip(r, c)) for c in zip(*o.rows)] for r in self.rows])
    def __repr__(self): return f"Matrix({self.rows})"

a, b = Matrix([[1, 2], [3, 4]]), Matrix([[5, 6], [7, 8]])
print(a + b)
print(a @ b)
