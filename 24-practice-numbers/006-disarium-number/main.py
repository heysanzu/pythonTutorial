def is_disarium(n):
    return n == sum(int(d) ** i for i, d in enumerate(str(n), start=1))

print([n for n in range(1, 2000) if is_disarium(n)])
