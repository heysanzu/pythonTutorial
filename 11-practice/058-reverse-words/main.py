sentence = "learn python every day"

print(" ".join(sentence.split()[::-1]))
print(" ".join(word[::-1] for word in sentence.split()))
print(sentence[::-1])
