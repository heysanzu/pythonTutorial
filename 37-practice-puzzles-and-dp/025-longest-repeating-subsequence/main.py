def lrs(s):
    t = [[0] * (len(s) + 1) for _ in range(len(s) + 1)]
    for i in range(1, len(s) + 1):
        for j in range(1, len(s) + 1):
            t[i][j] = t[i - 1][j - 1] + 1 if s[i - 1] == s[j - 1] and i != j else max(t[i - 1][j], t[i][j - 1])
    return t[-1][-1]

print(lrs("aabebcdd"), lrs("axxxy"), lrs("abc"))
