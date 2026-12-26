def to_gray(n):
    return n ^ (n >> 1)

def from_gray(g):
    n = 0
    while g:
        n ^= g
        g >>= 1
    return n

for n in range(8):
    print(f"{n} {n:03b} -> {to_gray(n):03b} -> {from_gray(to_gray(n))}")
