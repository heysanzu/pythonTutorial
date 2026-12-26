def pack(r, g, b):
    return (r << 16) | (g << 8) | b

def unpack(c):
    return (c >> 16) & 255, (c >> 8) & 255, c & 255

c = pack(255, 128, 0)
print(c, hex(c), unpack(c))
