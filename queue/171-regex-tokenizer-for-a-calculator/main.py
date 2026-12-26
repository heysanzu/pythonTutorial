import re

pattern = re.compile(r"\s*(?:(?P<num>\d+\.?\d*)|(?P<op>[-+*/()]))")
tokens = [(m.lastgroup, m.group(m.lastgroup)) for m in pattern.finditer("3.5 + (4 * 12) - 7 / 2")]
print(tokens)
