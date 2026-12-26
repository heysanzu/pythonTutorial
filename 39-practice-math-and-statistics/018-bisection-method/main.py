def bisect_root(f, lo, hi, tol=1e-9):
    while hi - lo > tol:
        mid = (lo + hi) / 2
        if f(lo) * f(mid) <= 0:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2

print(round(bisect_root(lambda x: x ** 3 - 10, 0, 5), 6))
print(round(bisect_root(lambda x: x - 2.5, 0, 10), 6))
