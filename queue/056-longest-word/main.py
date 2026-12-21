import re

def longest_word(sentence):
    words = re.findall(r"[A-Za-z']+", sentence)
    return max(words, key=len) if words else ""

print(longest_word("The quick brown fox jumped over the lazy dogs"))
print(longest_word("Hello, extraordinary world!"))
