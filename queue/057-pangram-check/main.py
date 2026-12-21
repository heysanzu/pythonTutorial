import string

def is_pangram(text):
    return set(string.ascii_lowercase) <= set(text.lower())

print(is_pangram("The quick brown fox jumps over the lazy dog"))
print(is_pangram("Python is great"))
