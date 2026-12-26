import string

def check(password):
    checks = {
        "at least 12 characters": len(password) >= 12,
        "lowercase letter": any(c.islower() for c in password),
        "uppercase letter": any(c.isupper() for c in password),
        "digit": any(c.isdigit() for c in password),
        "symbol": any(c in string.punctuation for c in password),
    }
    score = sum(checks.values())
    label = ["very weak", "weak", "fair", "good", "strong", "excellent"][score]
    missing = [rule for rule, ok in checks.items() if not ok]
    return label, missing

for password in ("abc", "Python2026", "Tr!cky-Passw0rd-42"):
    print(f"{password:<22}", *check(password))
