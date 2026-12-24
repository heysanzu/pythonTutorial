def first_repeat(text):
    seen = set()
    for ch in text:
        if ch in seen:
            return ch
        seen.add(ch)
    return None

for word in ("programming", "python", "abcdea"):
    print(word, first_repeat(word))
