def add_binary(a, b):
    result, carry = [], 0
    a, b = a[::-1], b[::-1]
    for i in range(max(len(a), len(b))):
        total = carry + (int(a[i]) if i < len(a) else 0) + (int(b[i]) if i < len(b) else 0)
        result.append(str(total % 2))
        carry = total // 2
    if carry:
        result.append("1")
    return "".join(reversed(result))

print(add_binary("1011", "110"), bin(0b1011 + 0b110)[2:])
