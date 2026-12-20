def permutations(items):
    result = []

    def build(current, remaining):
        if not remaining:
            result.append(current[:])
            return
        for i, item in enumerate(remaining):
            current.append(item)
            build(current, remaining[:i] + remaining[i + 1:])
            current.pop()

    build([], list(items))
    return result

def subsets(items):
    result = []

    def build(start, current):
        result.append(current[:])
        for i in range(start, len(items)):
            current.append(items[i])
            build(i + 1, current)
            current.pop()

    build(0, [])
    return result

def n_queens(n):
    solutions = []

    def place(row, cols):
        if row == n:
            solutions.append(cols[:])
            return
        for col in range(n):
            if all(col != c and abs(col - c) != row - r for r, c in enumerate(cols)):
                cols.append(col)
                place(row + 1, cols)
                cols.pop()

    place(0, [])
    return solutions

print(permutations("abc"))
print(subsets([1, 2, 3]))
print(len(n_queens(6)), n_queens(6)[0])
