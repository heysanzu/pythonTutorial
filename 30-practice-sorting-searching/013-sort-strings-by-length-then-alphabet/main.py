words = ["pear", "fig", "banana", "kiwi", "apple", "date"]
print(sorted(words, key=lambda w: (len(w), w)))
