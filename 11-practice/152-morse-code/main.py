MORSE = {
    "A": ".-", "B": "-...", "C": "-.-.", "D": "-..", "E": ".", "F": "..-.", "G": "--.",
    "H": "....", "I": "..", "J": ".---", "K": "-.-", "L": ".-..", "M": "--", "N": "-.",
    "O": "---", "P": ".--.", "Q": "--.-", "R": ".-.", "S": "...", "T": "-", "U": "..-",
    "V": "...-", "W": ".--", "X": "-..-", "Y": "-.--", "Z": "--..",
    "0": "-----", "1": ".----", "2": "..---", "3": "...--", "4": "....-",
    "5": ".....", "6": "-....", "7": "--...", "8": "---..", "9": "----.",
}
REVERSE = {code: char for char, code in MORSE.items()}

def encode(text):
    return " / ".join(" ".join(MORSE[c] for c in word) for word in text.upper().split())

def decode(code):
    return " ".join("".join(REVERSE[c] for c in word.split()) for word in code.split(" / "))

message = encode("SOS help 24")
print(message)
print(decode(message))
