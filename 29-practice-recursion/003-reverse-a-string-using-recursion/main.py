def reverse(text):
    return text if len(text) <= 1 else reverse(text[1:]) + text[0]

print(reverse("recursion"), reverse("a"), repr(reverse("")))
