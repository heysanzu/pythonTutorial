import re

pattern = re.compile(r"^(?:\+91[\s-]?)?[6-9]\d{4}[\s-]?\d{5}$")
for number in ("9876543210", "+91 98765 43210", "98765-43210", "1234567890", "98765 4321"):
    print(f"{number:<18}{bool(pattern.match(number))}")
