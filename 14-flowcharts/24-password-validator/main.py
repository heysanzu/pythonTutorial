def check(password):
    if len(password) < 8:
        return "Too short"
    if not any(c.isdigit() for c in password):
        return "Add a digit"
    if not any(c.isupper() for c in password):
        return "Add an uppercase letter"
    return "Password accepted"

for password in ("abc", "abcdefgh", "abcdefg1", "Abcdefg1"):
    print(f"{password:<10} {check(password)}")
