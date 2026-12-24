old = ["ana", "raj", "lee", "mia"]
new = ["raj", "lee", "sam", "zoe"]
print("left:  ", sorted(set(old) - set(new)))
print("joined:", sorted(set(new) - set(old)))
print("same:  ", sorted(set(old) & set(new)))
