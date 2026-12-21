def is_palindrome(n):
    original = n
    reverse = 0
    while n > 0:
        digit = n % 10
        reverse = reverse * 10 + digit
        n = n // 10
    return original == reverse

for n in (121, 123, 9009, 7):
    print(n, "Palindrome" if is_palindrome(n) else "Not palindrome")
