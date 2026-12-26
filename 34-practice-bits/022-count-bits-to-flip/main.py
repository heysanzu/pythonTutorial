def flips(a, b):
    return bin(a ^ b).count("1")

print(flips(29, 15), flips(10, 20), flips(8, 8))
