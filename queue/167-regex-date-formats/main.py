import re

pattern = re.compile(r"^(\d{4}-\d{2}-\d{2}|\d{2}/\d{2}/\d{4}|\d{1,2} [A-Z][a-z]{2} \d{4})$")
for text in ("2026-12-25", "25/12/2026", "25 Dec 2026", "2026/12/25", "Dec 25 2026"):
    print(f"{text:<14}{bool(pattern.match(text))}")
