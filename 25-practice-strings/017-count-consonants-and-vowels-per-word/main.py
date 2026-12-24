for word in "Python makes programming enjoyable".split():
    vowels = sum(ch in "aeiouAEIOU" for ch in word)
    print(f"{word:<12} vowels={vowels} consonants={len(word) - vowels}")
