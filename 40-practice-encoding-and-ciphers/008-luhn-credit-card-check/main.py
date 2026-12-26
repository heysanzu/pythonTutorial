def luhn(number):
    total = 0
    for i, d in enumerate(map(int, reversed(number.replace(" ", "")))):
        if i % 2:
            d = d * 2 - 9 if d > 4 else d * 2
        total += d
    return total % 10 == 0

for card in ("4539 1488 0343 6467", "8273 1232 7352 0569", "4111 1111 1111 1111"):
    print(card, luhn(card))
