import operator

OPERATIONS = {
    "+": operator.add, "-": operator.sub, "*": operator.mul,
    "/": operator.truediv, "**": operator.pow, "%": operator.mod,
}

def calculate(a, symbol, b):
    try:
        return OPERATIONS[symbol](a, b)
    except KeyError:
        return f"unknown operator {symbol!r}"
    except ZeroDivisionError:
        return "cannot divide by zero"

for expression in ((8, "+", 5), (8, "/", 0), (2, "**", 10), (17, "%", 5), (3, "?", 3)):
    print(*expression, "=", calculate(*expression))
