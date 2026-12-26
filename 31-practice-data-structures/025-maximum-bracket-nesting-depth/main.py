def max_depth(text):
    depth = best = 0
    for ch in text:
        if ch in "([{":
            depth += 1
            best = max(best, depth)
        elif ch in ")]}":
            depth -= 1
    return best

for text in ("(a[b]{c})", "((((x))))", "no brackets", "()()()"):
    print(text, max_depth(text))
