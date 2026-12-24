for n in (5, 10, 100):
    squares = n * (n + 1) * (2 * n + 1) // 6
    cubes = (n * (n + 1) // 2) ** 2
    print(n, squares == sum(i * i for i in range(1, n + 1)), squares, cubes == sum(i ** 3 for i in range(1, n + 1)), cubes)
