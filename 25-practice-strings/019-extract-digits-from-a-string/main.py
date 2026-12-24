import re

text = "Order 66 shipped on 2026-12-20 for 499 rupees"
print(re.findall(r"\d+", text))
print(sum(int(n) for n in re.findall(r"\d+", text)))
