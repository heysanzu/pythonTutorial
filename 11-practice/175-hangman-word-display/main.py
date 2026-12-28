word = "programming"
guessed = set()
for letter in "aeprogmin":
    guessed.add(letter)
    print(letter.upper(), " ".join(c if c in guessed else "_" for c in word))
