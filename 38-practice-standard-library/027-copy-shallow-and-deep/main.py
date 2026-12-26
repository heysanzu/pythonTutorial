import copy

original = {"name": "Sam", "scores": [90, 80]}
shallow, deep = copy.copy(original), copy.deepcopy(original)
original["scores"].append(70)
print(shallow["scores"], deep["scores"])
