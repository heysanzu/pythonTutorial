def mask(card):
    digits = card.replace(" ", "")
    return "*" * (len(digits) - 4) + digits[-4:]

for card in ("4111 1111 1111 1111", "5500000000000004"):
    print(mask(card))
