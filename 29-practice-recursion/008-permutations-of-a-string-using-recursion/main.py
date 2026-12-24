def permutations(s):
    if len(s) <= 1:
        return [s]
    return [s[i] + rest for i in range(len(s)) for rest in permutations(s[:i] + s[i + 1:])]

print(permutations("abc"))
print(len(permutations("abcd")))
