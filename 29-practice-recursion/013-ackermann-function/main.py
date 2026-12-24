import sys
sys.setrecursionlimit(10000)

def ackermann(m, n):
    if m == 0:
        return n + 1
    if n == 0:
        return ackermann(m - 1, 1)
    return ackermann(m - 1, ackermann(m, n - 1))

for m, n in ((0, 3), (1, 3), (2, 3), (3, 3)):
    print(f"A({m}, {n}) = {ackermann(m, n)}")
