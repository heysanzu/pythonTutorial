MORSE = {"A": ".-", "B": "-...", "C": "-.-.", "D": "-..", "E": ".", "F": "..-.", "G": "--.", "H": "....", "I": "..", "J": ".---", "K": "-.-", "L": ".-..", "M": "--", "N": "-.", "O": "---", "P": ".--.", "Q": "--.-", "R": ".-.", "S": "...", "T": "-", "U": "..-", "V": "...-", "W": ".--", "X": "-..-", "Y": "-.--", "Z": "--.."}
REVERSE = {v: k for k, v in MORSE.items()}

def encode(text):
    return " / ".join(" ".join(MORSE[c] for c in word) for word in text.upper().split())

def decode(code):
    return " ".join("".join(REVERSE[c] for c in word.split()) for word in code.split(" / "))

message = encode("code with python")
print(message)
print(decode(message))
