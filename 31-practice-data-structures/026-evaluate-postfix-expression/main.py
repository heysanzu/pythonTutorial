def evaluate(expr):
    stack = []
    for token in expr.split():
        if token in "+-*/":
            b, a = stack.pop(), stack.pop()
            stack.append({"+": a + b, "-": a - b, "*": a * b, "/": a / b}[token])
        else:
            stack.append(float(token))
    return stack[0]

for expr in ("3 4 + 2 *", "5 1 2 + 4 * + 3 -", "10 2 8 * + 3 -"):
    print(expr, "=", evaluate(expr))
