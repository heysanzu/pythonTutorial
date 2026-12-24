def is_kaprekar(n):
    square = str(n * n)
    for cut in range(1, len(square)):
        left, right = int(square[:cut]), int(square[cut:])
        if right > 0 and left + right == n:
            return True
    return n == 1

print([n for n in range(1, 1000) if is_kaprekar(n)])
