def remove_vowels(text):
    return "".join(ch for ch in text if ch.lower() not in "aeiou")

print(remove_vowels("Programming Language"))
print(remove_vowels("AEIOU aeiou"))
