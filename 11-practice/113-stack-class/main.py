class Stack:
    def __init__(self):
        self._items = []

    def push(self, item):
        self._items.append(item)

    def pop(self):
        if not self._items:
            raise IndexError("pop from empty stack")
        return self._items.pop()

    def peek(self):
        return self._items[-1] if self._items else None

    def __len__(self):
        return len(self._items)

    def __bool__(self):
        return bool(self._items)

stack = Stack()
for n in (10, 20, 30):
    stack.push(n)
print(stack.peek(), len(stack))
print(stack.pop(), stack.pop(), stack.pop())
print(bool(stack))

try:
    stack.pop()
except IndexError as error:
    print("Error:", error)
