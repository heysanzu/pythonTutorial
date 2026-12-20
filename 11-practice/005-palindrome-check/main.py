def is_palindrome(text):
    cleaned = [ch.lower() for ch in text if ch.isalnum()]
    return cleaned == cleaned[::-1]

for sample in ("level", "Python", "A man, a plan, a canal: Panama", "12321"):
    print(f"{sample!r:40} {is_palindrome(sample)}")
