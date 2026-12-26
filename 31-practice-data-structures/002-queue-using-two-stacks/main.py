class Queue:
    def __init__(self):
        self.inbox, self.outbox = [], []

    def enqueue(self, x):
        self.inbox.append(x)

    def dequeue(self):
        if not self.outbox:
            while self.inbox:
                self.outbox.append(self.inbox.pop())
        return self.outbox.pop()

q = Queue()
for n in (1, 2, 3):
    q.enqueue(n)
print(q.dequeue(), q.dequeue())
q.enqueue(4)
print(q.dequeue(), q.dequeue())
