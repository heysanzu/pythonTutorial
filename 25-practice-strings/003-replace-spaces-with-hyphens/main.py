import re

def slugify(text):
    words = re.findall(r"[a-z0-9]+", text.lower())
    return "-".join(words)

print(slugify("Learn Python: Zero to Hero!"))
print(slugify("  Hello,   World  "))
