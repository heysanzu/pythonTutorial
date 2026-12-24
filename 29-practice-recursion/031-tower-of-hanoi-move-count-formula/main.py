def moves(n):
    return 0 if n == 0 else 2 * moves(n - 1) + 1

for n in range(1, 11):
    print(n, moves(n), 2 ** n - 1)
