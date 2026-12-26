from functools import singledispatch

@singledispatch
def describe(x):
    return f"something: {x!r}"

@describe.register
def _(x: int):
    return f"integer {x}"

@describe.register
def _(x: list):
    return f"list of {len(x)} items"

for value in (5, [1, 2, 3], "hi"):
    print(describe(value))
