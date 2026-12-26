def indian_format(n):
    s = str(abs(n))
    head, tail = s[:-3], s[-3:]
    groups = []
    while head:
        groups.insert(0, head[-2:])
        head = head[:-2]
    return ("-" if n < 0 else "") + ",".join(groups + [tail])

for n in (999, 1000, 123456, 1234567, 987654321, -4500000):
    print(n, indian_format(n))
