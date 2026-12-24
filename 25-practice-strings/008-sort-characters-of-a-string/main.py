from collections import Counter

text = "hello world"
print("".join(sorted(text.replace(" ", ""))))
print([c for c, _ in Counter(text.replace(" ", "")).most_common()])
