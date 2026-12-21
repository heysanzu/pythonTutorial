from collections import Counter

def is_anagram(a, b):
    clean = lambda s: [ch.lower() for ch in s if ch.isalpha()]
    return Counter(clean(a)) == Counter(clean(b))

pairs = [("listen", "silent"), ("Dormitory", "dirty room"), ("hello", "world"), ("Astronomer", "Moon starer")]
for a, b in pairs:
    print(f"{a!r} and {b!r}: {is_anagram(a, b)}")
