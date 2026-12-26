from collections import Counter

def shift(text, k):
    return "".join(chr((ord(c) - 97 + k) % 26 + 97) if c.isalpha() else c for c in text)

plain = "seven eleven eyes were never kept between the three trees where the green leaves sheltered every deer"
secret = shift(plain, 9)
common = Counter(c for c in secret if c.isalpha()).most_common(1)[0][0]
key = (ord(common) - ord("e")) % 26
print("most common letter:", common, "guessed key:", key)
print(shift(secret, -key))
