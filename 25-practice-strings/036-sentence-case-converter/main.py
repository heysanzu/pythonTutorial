import re

text = "this is one. here is another! and a third? yes"
print(re.sub(r"(^|[.!?]\s+)([a-z])", lambda m: m.group(1) + m.group(2).upper(), text))
