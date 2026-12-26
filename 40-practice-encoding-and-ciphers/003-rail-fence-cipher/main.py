def encode(text, rails):
    rows = [[] for _ in range(rails)]
    row, step = 0, 1
    for ch in text:
        rows[row].append(ch)
        if row == 0:
            step = 1
        elif row == rails - 1:
            step = -1
        row += step
    return "".join("".join(r) for r in rows)

print(encode("WEAREDISCOVEREDFLEEATONCE", 3))
print(encode("HELLOWORLD", 2))
