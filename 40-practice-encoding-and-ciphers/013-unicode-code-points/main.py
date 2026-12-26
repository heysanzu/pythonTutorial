import unicodedata

for ch in "A", "z", "\u00e9", "\u20b9", "\u4e2d":
    print(repr(ch), ord(ch), hex(ord(ch)), unicodedata.name(ch))
