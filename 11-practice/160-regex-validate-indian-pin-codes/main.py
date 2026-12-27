import re

for pin in ("800001", "012345", "80001", "8000011", "ab1234"):
    print(pin, bool(re.fullmatch(r"[1-9]\d{5}", pin)))
