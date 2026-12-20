def to_binary(n):
    if n == 0:
        return "0"
    bits = []
    while n:
        n, remainder = divmod(n, 2)
        bits.append(str(remainder))
    return "".join(reversed(bits))

for n in (0, 5, 45, 255):
    print(n, "->", to_binary(n), bin(n)[2:], format(n, "b"))
