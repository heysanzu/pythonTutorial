table = str.maketrans({"a": "4", "e": "3", "i": "1", "o": "0", "s": "5", "t": "7"})

def to_leet(text):
    return text.lower().translate(table)

print(to_leet("Python is elite"))
print(to_leet("Learn to code every day"))
