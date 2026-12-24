def acronym(phrase):
    return "".join(w[0].upper() for w in phrase.split())

for phrase in ("portable network graphics", "as soon as possible", "central processing unit"):
    print(phrase, "->", acronym(phrase))
