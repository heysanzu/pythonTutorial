def is_subsequence(small, big):
    it = iter(big)
    return all(ch in it for ch in small)

for small, big in (("ace", "abcde"), ("aec", "abcde"), ("", "xyz")):
    print(small, big, is_subsequence(small, big))
