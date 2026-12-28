import re

text = "cat concatenate category cat's scatter"
print(re.findall(r"cat", text))
print(re.findall(r"\bcat\b", text))
