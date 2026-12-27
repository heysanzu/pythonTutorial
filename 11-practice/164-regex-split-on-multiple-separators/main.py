import re

print(re.split(r"[,;\s]+", "red, green;blue  yellow,orange"))
print(re.split(r"(\d)", "a1b2c3"))
