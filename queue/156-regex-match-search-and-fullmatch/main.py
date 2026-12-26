import re

text = "order 66 ready"
print(re.match(r"order", text) is not None, re.match(r"66", text) is not None)
print(re.search(r"\d+", text).group(), re.search(r"\d+", text).span())
print(re.fullmatch(r"order \d+ ready", text) is not None, re.fullmatch(r"\d+", "123") is not None)
