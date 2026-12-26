def add(p, q):
    n = max(len(p), len(q))
    p, q = [0] * (n - len(p)) + p, [0] * (n - len(q)) + q
    return [a + b for a, b in zip(p, q)]

def multiply(p, q):
    out = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i + j] += a * b
    return out

print(add([1, 2, 3], [4, 5]), multiply([1, 1], [1, -1]), multiply([1, 2], [1, 2]))
