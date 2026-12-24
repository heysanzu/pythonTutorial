def decode(s):
    out, i = "", 0
    while i < len(s):
        if s[i].isdigit():
            j = i
            while s[j].isdigit():
                j += 1
            k, depth, start = int(s[i:j]), 1, j + 1
            j += 1
            while depth:
                depth += (s[j] == "[") - (s[j] == "]")
                j += 1
            out += k * decode(s[start:j - 1])
            i = j
        else:
            out += s[i]
            i += 1
    return out

print(decode("3[ab]2[c]"))
print(decode("2[a2[b]]d"))
