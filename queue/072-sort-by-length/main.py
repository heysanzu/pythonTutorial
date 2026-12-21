words = ["banana", "fig", "apple", "kiwi", "cherry", "date"]

print(sorted(words, key=len))
print(sorted(words, key=lambda w: (len(w), w)))
print(sorted(words, key=len, reverse=True))
