sentence = "Programming in Python is fun and rewarding"
words = sentence.split()
print("shortest:", min(words, key=len))
print("longest: ", max(words, key=len))
