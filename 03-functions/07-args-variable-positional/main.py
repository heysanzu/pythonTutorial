def total(*args):
    print("args is", args)
    return sum(args)

print(total(1, 2, 3, 4))
print(total())
numbers = [5, 10, 15]
print(total(*numbers))

def describe(first, *others):
    return f"first={first}, others={others}"

print(describe("a"))
print(describe("a", "b", "c"))
print(max(3, 9, 4))
