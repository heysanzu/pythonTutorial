def is_keith(n):
    digits = [int(d) for d in str(n)]
    k = len(digits)
    seq = digits[:]
    while seq[-1] < n:
        seq.append(sum(seq[-k:]))
    return seq[-1] == n and n > 9

print([n for n in range(10, 1000) if is_keith(n)])
