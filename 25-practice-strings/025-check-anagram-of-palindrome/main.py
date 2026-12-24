from collections import Counter

def can_form_palindrome(s):
    odd = sum(1 for c in Counter(s.replace(" ", "").lower()).values() if c % 2)
    return odd <= 1

for text in ("civic", "ivicc", "hello", "taco cat", "aabb"):
    print(text, can_form_palindrome(text))
