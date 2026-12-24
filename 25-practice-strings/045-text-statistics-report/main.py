import re

text = "Python is simple. It is also powerful! Do you agree?"
sentences = [s for s in re.split(r"[.!?]", text) if s.strip()]
words = text.split()
print("sentences:", len(sentences))
print("words:", len(words))
print("characters:", len(text))
print("average word length:", round(sum(len(w.strip('.!?')) for w in words) / len(words), 2))
