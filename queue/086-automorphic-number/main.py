def is_automorphic(n):
    return str(n * n).endswith(str(n))

print([n for n in range(1, 10000) if is_automorphic(n)])
