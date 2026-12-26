from decimal import Decimal, ROUND_HALF_UP

print(0.1 + 0.2, Decimal("0.1") + Decimal("0.2"))
price = Decimal("19.99")
total = (price * 3 * Decimal("1.18")).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
print(total)
