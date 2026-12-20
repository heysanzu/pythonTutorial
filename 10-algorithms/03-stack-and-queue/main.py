from collections import deque

stack = []
for item in "abc":
    stack.append(item)
print(stack.pop(), stack.pop(), stack)

queue = deque()
for item in "abc":
    queue.append(item)
print(queue.popleft(), queue.popleft(), list(queue))

def balanced(text):
    pairs = {")": "(", "]": "[", "}": "{"}
    seen = []
    for ch in text:
        if ch in "([{":
            seen.append(ch)
        elif ch in pairs:
            if not seen or seen.pop() != pairs[ch]:
                return False
    return not seen

print(balanced("{[()]}"), balanced("{[(])}"), balanced("(("))
