import copy

a = [1, 2, 3]
b = a
c = a.copy()
a.append(4)
print("alias b:", b, "| copy c:", c, "| same list:", a is b, a is c)

original = [[1, 2], [3, 4]]
shallow = original.copy()
deep = copy.deepcopy(original)
original[0].append(99)
print("shallow:", shallow)
print("deep:   ", deep)
