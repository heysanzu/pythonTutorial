def swap_ends(s):
    if len(s) < 2:
        return s
    return s[-1] + s[1:-1] + s[0]

for word in ("python", "ab", "a", "level"):
    print(word, swap_ends(word))
