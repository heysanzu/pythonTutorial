def to_postfix(expr):
    prec = {"+": 1, "-": 1, "*": 2, "/": 2}
    out, ops = [], []
    for t in expr.split():
        if t.isdigit():
            out.append(t)
        elif t == "(":
            ops.append(t)
        elif t == ")":
            while ops[-1] != "(":
                out.append(ops.pop())
            ops.pop()
        else:
            while ops and ops[-1] != "(" and prec[ops[-1]] >= prec[t]:
                out.append(ops.pop())
            ops.append(t)
    return " ".join(out + ops[::-1])

for e in ("3 + 4 * 2", "( 1 + 2 ) * ( 3 + 4 )", "10 - 4 - 3"):
    print(e, "->", to_postfix(e))
