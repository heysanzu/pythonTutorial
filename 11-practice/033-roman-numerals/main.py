VALUES = [(1000, "M"), (900, "CM"), (500, "D"), (400, "CD"), (100, "C"), (90, "XC"),
          (50, "L"), (40, "XL"), (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")]

def to_roman(n):
    result = ""
    for value, symbol in VALUES:
        while n >= value:
            result += symbol
            n -= value
    return result

def from_roman(text):
    lookup = {symbol: value for value, symbol in VALUES if len(symbol) == 1}
    total = 0
    for i, ch in enumerate(text):
        if i + 1 < len(text) and lookup[ch] < lookup[text[i + 1]]:
            total -= lookup[ch]
        else:
            total += lookup[ch]
    return total

for n in (4, 9, 58, 1994, 2026):
    roman = to_roman(n)
    print(n, roman, from_roman(roman))
