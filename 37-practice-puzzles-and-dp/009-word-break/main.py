def word_break(s, words):
    ok = [True] + [False] * len(s)
    for i in range(1, len(s) + 1):
        ok[i] = any(ok[j] and s[j:i] in words for j in range(i))
    return ok[-1]

words = {"leet", "code", "apple", "pen", "applepen"}
print(word_break("leetcode", words), word_break("applepenapple", words), word_break("catsandog", words))
