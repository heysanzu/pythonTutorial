ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
TENS = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()

def small(n):
    if n < 20:
        return ONES[n]
    if n < 100:
        return TENS[n // 10] + ("-" + ONES[n % 10] if n % 10 else "")
    return ONES[n // 100] + " hundred" + (" " + small(n % 100) if n % 100 else "")

def indian(n):
    parts = []
    for name, size in (("crore", 10 ** 7), ("lakh", 10 ** 5), ("thousand", 1000)):
        q, n = divmod(n, size)
        if q:
            parts.append(f"{small(q)} {name}")
    if n or not parts:
        parts.append(small(n))
    return " ".join(parts)

for n in (7, 1500, 250000, 12345678, 100000000):
    print(f"{n:>10} {indian(n)}")
