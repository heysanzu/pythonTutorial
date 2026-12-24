def kind(s):
    if s.isdigit():
        return "digits only"
    if s.isalpha():
        return "letters only"
    if s.isalnum():
        return "letters and digits"
    return "has other characters"

for s in ("12345", "python", "py3", "py 3!", ""):
    print(repr(s), kind(s))
