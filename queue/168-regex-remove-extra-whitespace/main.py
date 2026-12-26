import re

text = "  too    many   spaces\there \n and lines  "
print(repr(re.sub(r"\s+", " ", text).strip()))
