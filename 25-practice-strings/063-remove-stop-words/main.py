stop = {"the", "a", "an", "is", "are", "of", "in", "on", "and", "to"}
sentence = "The cat is on the mat and the dog is in the garden"
print([w for w in sentence.lower().split() if w not in stop])
