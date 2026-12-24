def find_all(text, pattern):
    positions, start = [], 0
    while (i := text.find(pattern, start)) != -1:
        positions.append(i)
        start = i + 1
    return positions

print(find_all("abababa", "aba"))
print(find_all("hello", "z"))
