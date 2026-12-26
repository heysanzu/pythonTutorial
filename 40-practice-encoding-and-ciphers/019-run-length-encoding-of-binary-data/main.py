def rle(data):
    out, i = [], 0
    while i < len(data):
        j = i
        while j < len(data) and data[j] == data[i] and j - i < 255:
            j += 1
        out.append((data[i], j - i))
        i = j
    return out

data = bytes([0] * 10 + [255] * 4 + [7] * 3 + [0] * 6)
packed = rle(data)
print(packed)
print(len(data), "bytes ->", len(packed) * 2, "bytes")
