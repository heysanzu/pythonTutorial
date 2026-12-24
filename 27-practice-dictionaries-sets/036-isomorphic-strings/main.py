def isomorphic(a, b):
    if len(a) != len(b):
        return False
    forward, backward = {}, {}
    for x, y in zip(a, b):
        if forward.setdefault(x, y) != y or backward.setdefault(y, x) != x:
            return False
    return True

for pair in (("egg", "add"), ("foo", "bar"), ("paper", "title")):
    print(pair, isomorphic(*pair))
