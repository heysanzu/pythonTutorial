from functools import partial

def power(base, exponent):
    return base ** exponent

square, cube = partial(power, exponent=2), partial(power, exponent=3)
print([square(n) for n in range(1, 6)], [cube(n) for n in range(1, 6)])
