def count_letters(text):
    vowels = consonants = 0
    for ch in text.lower():
        if ch.isalpha():
            if ch in "aeiou":
                vowels += 1
            else:
                consonants += 1
    return vowels, consonants

text = "Programming in Python is fun"
v, c = count_letters(text)
print(f"vowels={v} consonants={c}")
