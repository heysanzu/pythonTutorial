def column_name(n):
    name = ""
    while n:
        n, r = divmod(n - 1, 26)
        name = chr(65 + r) + name
    return name

print([column_name(n) for n in (1, 26, 27, 52, 53, 702, 703)])
