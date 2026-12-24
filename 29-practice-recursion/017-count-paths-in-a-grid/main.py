from functools import lru_cache

@lru_cache(maxsize=None)
def paths(rows, cols):
    if rows == 1 or cols == 1:
        return 1
    return paths(rows - 1, cols) + paths(rows, cols - 1)

for size in ((2, 2), (3, 3), (3, 7), (10, 10)):
    print(size, paths(*size))
