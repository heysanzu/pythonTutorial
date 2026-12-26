class Node:
    def __init__(self, value):
        self.value, self.prev, self.next = value, None, None

class DoublyLinkedList:
    def __init__(self):
        self.head = self.tail = None

    def append(self, value):
        node = Node(value)
        if not self.head:
            self.head = self.tail = node
        else:
            node.prev, self.tail.next, self.tail = self.tail, node, node

    def remove(self, value):
        node = self.head
        while node and node.value != value:
            node = node.next
        if not node:
            return
        if node.prev: node.prev.next = node.next
        else: self.head = node.next
        if node.next: node.next.prev = node.prev
        else: self.tail = node.prev

    def forward(self):
        node, out = self.head, []
        while node:
            out.append(node.value)
            node = node.next
        return out

    def backward(self):
        node, out = self.tail, []
        while node:
            out.append(node.value)
            node = node.prev
        return out

d = DoublyLinkedList()
for n in (1, 2, 3, 4):
    d.append(n)
d.remove(3)
print(d.forward(), d.backward())
