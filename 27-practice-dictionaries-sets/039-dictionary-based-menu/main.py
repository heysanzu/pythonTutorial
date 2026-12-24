def add(a, b): return a + b
def sub(a, b): return a - b
def mul(a, b): return a * b

actions = {"add": add, "sub": sub, "mul": mul}
for name in ("add", "mul", "sub"):
    print(name, actions[name](12, 5))
