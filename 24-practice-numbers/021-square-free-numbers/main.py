def is_square_free(n):
    return all(n % (d * d) for d in range(2, int(n ** 0.5) + 1))

print([n for n in range(1, 60) if is_square_free(n)])
