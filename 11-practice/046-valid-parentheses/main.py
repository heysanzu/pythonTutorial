def is_valid(text):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in text:
        if ch in pairs.values():
            stack.append(ch)
        elif ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False
    return not stack

for sample in ("()", "()[]{}", "(]", "([)]", "{[()]}", "((", ""):
    print(f"{sample!r:12} {is_valid(sample)}")
