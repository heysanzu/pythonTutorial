def longest_common_substring(a, b):
    best, end = 0, 0
    table = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            if a[i - 1] == b[j - 1]:
                table[i][j] = table[i - 1][j - 1] + 1
                if table[i][j] > best:
                    best, end = table[i][j], i
    return a[end - best:end]

print(longest_common_substring("programming", "grammar"))
print(longest_common_substring("abcdef", "zcdemf"))
