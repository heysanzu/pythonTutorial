from collections import Counter

def most_common_char(text):
    letters = [ch.lower() for ch in text if ch.isalpha()]
    char, count = Counter(letters).most_common(1)[0]
    return char, count

print(most_common_char("Programming is fun"))
print(most_common_char("abcabc"))
