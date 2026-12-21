import math

AREAS = {
    "circle": lambda r: math.pi * r ** 2,
    "square": lambda s: s ** 2,
    "rectangle": lambda w, h: w * h,
    "triangle": lambda b, h: 0.5 * b * h,
    "trapezium": lambda a, b, h: 0.5 * (a + b) * h,
}

for shape, args in (("circle", (5,)), ("square", (4,)), ("rectangle", (3, 7)), ("triangle", (6, 4)), ("trapezium", (3, 5, 4))):
    print(f"{shape:<10}{args!s:<12}{AREAS[shape](*args):>8.2f}")
