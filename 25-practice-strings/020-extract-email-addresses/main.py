import re

text = "Contact sam@example.com or support@python.org. Not an email: user@."
print(re.findall(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+", text))
