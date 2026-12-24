def to_binary(n):
    return str(n) if n < 2 else to_binary(n // 2) + str(n % 2)

print([to_binary(n) for n in (0, 1, 5, 10, 255)])
