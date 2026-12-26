n = 0b1010
print(bin(n | (1 << 0)), bin(n & ~(1 << 1)), bin(n ^ (1 << 3)))
