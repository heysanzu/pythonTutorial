def xor(data, key):
    return bytes(b ^ key[i % len(key)] for i, b in enumerate(data))

secret = xor(b"attack at dawn", b"key")
print(secret.hex())
print(xor(secret, b"key"))
