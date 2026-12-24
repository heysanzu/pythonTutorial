import string

def check(password):
    rules = {
        "8+ characters": len(password) >= 8,
        "uppercase": any(c.isupper() for c in password),
        "lowercase": any(c.islower() for c in password),
        "digit": any(c.isdigit() for c in password),
        "symbol": any(c in string.punctuation for c in password),
    }
    return [name for name, ok in rules.items() if not ok]

for pw in ("abc", "Password1", "Str0ng!Pass"):
    print(pw, "missing:", check(pw) or "nothing")
