from itertools import groupby

def squeeze(text):
    return "".join(key for key, _ in groupby(text))

print(squeeze("aaabbbcccaaa"))
print(squeeze("mississippi"))
