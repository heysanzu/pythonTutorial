def capitalize_words(text):
    return " ".join(word[:1].upper() + word[1:].lower() for word in text.split(" "))

print(capitalize_words("learn python the fun way"))
print(capitalize_words("hELLO wORLD"))
print("they're here".title(), "|", capitalize_words("they're here"))
