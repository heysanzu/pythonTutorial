import re

text = "price 10 and 25 and 7"
print(re.sub(r"\d+", lambda m: str(int(m.group()) * 2), text))
print(re.sub(r"(\w+) (\w+)", r"\2 \1", "hello world"))
