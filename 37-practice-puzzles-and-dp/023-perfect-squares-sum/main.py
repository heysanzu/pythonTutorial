def squares_needed(n):
    best = [0] + [n] * n
    for i in range(1, n + 1):
        j = 1
        while j * j <= i:
            best[i] = min(best[i], best[i - j * j] + 1)
            j += 1
    return best[n]

print([(n, squares_needed(n)) for n in (1, 12, 13, 27, 50, 99)])
