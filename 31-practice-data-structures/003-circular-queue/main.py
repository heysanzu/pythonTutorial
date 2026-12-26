class CircularQueue:
    def __init__(self, size):
        self.data, self.head, self.count = [None] * size, 0, 0

    def enqueue(self, x):
        if self.count == len(self.data):
            raise OverflowError("queue full")
        self.data[(self.head + self.count) % len(self.data)] = x
        self.count += 1

    def dequeue(self):
        x = self.data[self.head]
        self.head = (self.head + 1) % len(self.data)
        self.count -= 1
        return x

q = CircularQueue(3)
for n in (1, 2, 3):
    q.enqueue(n)
print(q.dequeue(), q.dequeue())
q.enqueue(4); q.enqueue(5)
print(q.data, [q.dequeue() for _ in range(3)])
