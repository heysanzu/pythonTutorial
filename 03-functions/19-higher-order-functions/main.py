def apply(func, value):
    return func(value)

print(apply(abs, -5), apply(str.upper, "hi"), apply(lambda x: x * x, 7))

def make_adder(n):
    def add(x):
        return x + n
    return add

add5 = make_adder(5)
print(add5(10), make_adder(100)(1))

operations = {"double": lambda x: x * 2, "square": lambda x: x ** 2, "negate": lambda x: -x}
for name, fn in operations.items():
    print(name, fn(6))

def compose(f, g):
    return lambda x: f(g(x))

inc_then_double = compose(lambda x: x * 2, lambda x: x + 1)
print(inc_then_double(4))
