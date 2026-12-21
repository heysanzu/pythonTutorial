def swap_case(text):
    result = []
    for ch in text:
        if "a" <= ch <= "z":
            result.append(chr(ord(ch) - 32))
        elif "A" <= ch <= "Z":
            result.append(chr(ord(ch) + 32))
        else:
            result.append(ch)
    return "".join(result)

sample = "Hello World 123"
print(swap_case(sample), swap_case(sample) == sample.swapcase())
