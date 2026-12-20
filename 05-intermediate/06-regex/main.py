import re

text = "Call 6299268018 or 9876543210. Mail: user@example.com"

print(re.findall(r"\d{10}", text))

email = re.search(r"[\w.]+@[\w.]+\.\w+", text)
print(email.group())

print(re.sub(r"\d", "#", "Order 12345"))

date = re.match(r"(\d{4})-(\d{2})-(\d{2})", "2026-12-20")
year, month, day = date.groups()
print(year, month, day)

def valid_username(name):
    return bool(re.fullmatch(r"[a-z][a-z0-9_]{2,15}", name))

print(valid_username("sanzu_01"), valid_username("1bad"))
