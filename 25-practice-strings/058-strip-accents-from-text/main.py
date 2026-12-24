import unicodedata

def strip_accents(text):
    decomposed = unicodedata.normalize("NFD", text)
    return "".join(c for c in decomposed if not unicodedata.combining(c))

print(strip_accents("caf\u00e9 cr\u00e8me br\u00fbl\u00e9e na\u00efve"))
