def calculate(a, op, b):
    if op == "+":
        return a + b
    elif op == "-":
        return a - b
    elif op == "*":
        return a * b
    elif op == "/":
        return "Cannot divide by zero" if b == 0 else a / b
    return "Invalid operator"

for expression in ((8, "+", 2), (8, "-", 2), (8, "*", 2), (8, "/", 0), (8, "/", 2), (8, "^", 2)):
    print(*expression, "=", calculate(*expression))
