import string

text = "Hello, World! It's 5 o'clock; (really?)"

print("".join(ch for ch in text if ch not in string.punctuation))
print(text.translate(str.maketrans("", "", string.punctuation)))
