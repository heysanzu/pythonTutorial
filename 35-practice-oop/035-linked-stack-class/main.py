class Stack:
    class Node:
        def __init__(self, value, next):
            self.value, self.next = value, next

    def __init__(self):
        self.head, self.size = None, 0

    def push(self, value):
        self.head = self.Node(value, self.head)
        self.size += 1

    def pop(self):
        node, self.head = self.head, self.head.next
        self.size -= 1
        return node.value

s = Stack()
for n in (1, 2, 3):
    s.push(n)
print(s.pop(), s.pop(), s.size)
