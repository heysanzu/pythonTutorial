from itertools import groupby

def compress(text):
    return "".join(f"{key}{len(list(group))}" for key, group in groupby(text))

def expand(text):
    result, i = "", 0
    while i < len(text):
        char, i = text[i], i + 1
        digits = ""
        while i < len(text) and text[i].isdigit():
            digits, i = digits + text[i], i + 1
        result += char * int(digits)
    return result

packed = compress("aaabbbccddddd")
print(packed, expand(packed))
