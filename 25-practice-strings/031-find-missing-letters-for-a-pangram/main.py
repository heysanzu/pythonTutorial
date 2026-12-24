import string

def missing(text):
    return "".join(sorted(set(string.ascii_lowercase) - set(text.lower())))

print(repr(missing("The quick brown fox jumps over the lazy dog")))
print(repr(missing("Python is great")))
