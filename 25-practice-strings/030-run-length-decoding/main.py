import re

def decode(text):
    return "".join(ch * int(n) for ch, n in re.findall(r"(\D)(\d+)", text))

print(decode("a3b2c1"))
print(decode("x10y2"))
