small = {"a", "an", "the", "and", "or", "of", "in", "on", "to", "for"}

def title(text):
    words = text.lower().split()
    return " ".join(w if i and w in small else w.capitalize() for i, w in enumerate(words))

print(title("the art of war and the lord of the rings"))
