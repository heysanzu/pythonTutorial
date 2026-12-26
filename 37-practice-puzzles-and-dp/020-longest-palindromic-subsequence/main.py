def lps(s):
    r = s[::-1]
    t = [[0] * (len(s) + 1) for _ in range(len(s) + 1)]
    for i in range(1, len(s) + 1):
        for j in range(1, len(s) + 1):
            t[i][j] = t[i - 1][j - 1] + 1 if s[i - 1] == r[j - 1] else max(t[i - 1][j], t[i][j - 1])
    return t[-1][-1]

print(lps("bbbab"), lps("cbbd"), lps("agbcba"))
