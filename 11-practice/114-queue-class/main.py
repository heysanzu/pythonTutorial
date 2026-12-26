from collections import deque

class Queue:
    def __init__(self, capacity):
        self.capacity = capacity
        self._items = deque()

    def enqueue(self, item):
        if len(self._items) >= self.capacity:
            raise OverflowError("queue is full")
        self._items.append(item)

    def dequeue(self):
        if not self._items:
            raise IndexError("queue is empty")
        return self._items.popleft()

    def __len__(self):
        return len(self._items)

    def __iter__(self):
        return iter(self._items)

q = Queue(3)
for name in ("Ana", "Raj", "Lee"):
    q.enqueue(name)
print(list(q), len(q))

try:
    q.enqueue("Mia")
except OverflowError as error:
    print("Error:", error)

print(q.dequeue(), list(q))
