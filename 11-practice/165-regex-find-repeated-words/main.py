import re

text = "This is is a test of the the system"
print(re.findall(r"\b(\w+) \1\b", text))
print(re.sub(r"\b(\w+) \1\b", r"\1", text))
