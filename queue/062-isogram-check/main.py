def is_isogram(word):
    letters = [ch.lower() for ch in word if ch.isalpha()]
    return len(letters) == len(set(letters))

for word in ("python", "lumberjack", "banana", "Dermatoglyphics"):
    print(word, is_isogram(word))
