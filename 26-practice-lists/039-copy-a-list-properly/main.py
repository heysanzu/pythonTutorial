import copy

original = [[1, 2], [3, 4]]
alias = original
shallow = original.copy()
deep = copy.deepcopy(original)
original[0][0] = 99
print("alias:  ", alias)
print("shallow:", shallow)
print("deep:   ", deep)
