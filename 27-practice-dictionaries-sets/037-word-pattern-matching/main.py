def word_pattern(pattern, sentence):
    words = sentence.split()
    if len(pattern) != len(words):
        return False
    return len(set(pattern)) == len(set(words)) == len(set(zip(pattern, words)))

print(word_pattern("abba", "dog cat cat dog"))
print(word_pattern("abba", "dog cat cat fish"))
print(word_pattern("aaaa", "dog cat cat dog"))
