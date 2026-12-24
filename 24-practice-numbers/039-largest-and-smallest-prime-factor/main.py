def factors(n):
    f, d = [], 2
    while d * d <= n:
        while n % d == 0:
            f.append(d)
            n //= d
        d += 1
    if n > 1:
        f.append(n)
    return f

for n in (84, 97, 600851475143 // 1000, 1001):
    f = factors(n)
    print(n, "smallest", f[0], "largest", f[-1])
