ONES = ("zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen "
        "fifteen sixteen seventeen eighteen nineteen").split()
TENS = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()

def below_thousand(n):
    words = []
    if n >= 100:
        words.append(ONES[n // 100] + " hundred")
        n %= 100
    if n >= 20:
        words.append(TENS[n // 10] + ("-" + ONES[n % 10] if n % 10 else ""))
    elif n or not words:
        words.append(ONES[n])
    return " ".join(words)

def spell(n):
    if n < 1000:
        return below_thousand(n)
    thousands, rest = divmod(n, 1000)
    text = below_thousand(thousands) + " thousand"
    return text + (" " + below_thousand(rest) if rest else "")

for n in (0, 13, 40, 99, 100, 342, 4521, 90001, 999999):
    print(f"{n:>7}  {spell(n)}")
