def bit_set(n, position):
    return (n >> position) & 1 == 1

n = 0b101101
print([bit_set(n, i) for i in range(6)])
