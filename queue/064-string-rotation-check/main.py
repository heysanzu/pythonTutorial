def is_rotation(a, b):
    return len(a) == len(b) and b in a + a

print(is_rotation("waterbottle", "erbottlewat"))
print(is_rotation("python", "thonpy"))
print(is_rotation("python", "pythno"))
