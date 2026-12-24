def dedupe(text):
    return "".join(dict.fromkeys(text))

print(dedupe("programming"))
print(dedupe("mississippi"))
