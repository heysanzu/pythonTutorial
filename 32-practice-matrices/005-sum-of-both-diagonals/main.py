m = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
n = len(m)
main = sum(m[i][i] for i in range(n))
other = sum(m[i][n - 1 - i] for i in range(n))
print(main, other, main + other - (m[n // 2][n // 2] if n % 2 else 0))
