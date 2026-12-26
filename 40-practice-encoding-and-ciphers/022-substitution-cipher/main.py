import random
import string

random.seed(7)
letters = list(string.ascii_lowercase)
shuffled = letters[:]
random.shuffle(shuffled)
enc = str.maketrans("".join(letters), "".join(shuffled))
dec = str.maketrans("".join(shuffled), "".join(letters))
secret = "meet me at the library".translate(enc)
print("".join(shuffled))
print(secret)
print(secret.translate(dec))
