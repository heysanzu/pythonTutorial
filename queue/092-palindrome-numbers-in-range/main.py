def is_palindrome(n):
    text = str(n)
    return text == text[::-1]

found = [n for n in range(100, 300) if is_palindrome(n)]
print(found)
print(len(found), "palindromes")
