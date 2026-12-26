READ, WRITE, EXEC = 4, 2, 1

def describe(mode):
    return "".join(c if mode & bit else "-" for c, bit in (("r", READ), ("w", WRITE), ("x", EXEC)))

for mode in (7, 6, 5, 4, 0):
    print(mode, describe(mode))
