for ch in ("a", "\u00e9", "\u20b9", "\u4e2d", "\U0001F600"):
    print(repr(ch), len(ch.encode("utf-8")), ch.encode("utf-8"))
