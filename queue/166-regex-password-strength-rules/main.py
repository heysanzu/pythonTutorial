import re

pattern = re.compile(r"^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[^\w\s]).{8,}$")
for pw in ("abc", "Password1", "Str0ng!Pass", "NOLOWER1!", "alllower1!"):
    print(f"{pw:<14}{bool(pattern.match(pw))}")
