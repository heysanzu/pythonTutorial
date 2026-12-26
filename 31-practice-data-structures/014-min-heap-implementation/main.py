class MinHeap:
    def __init__(self):
        self.a = []

    def push(self, x):
        self.a.append(x)
        i = len(self.a) - 1
        while i and self.a[(i - 1) // 2] > self.a[i]:
            self.a[(i - 1) // 2], self.a[i] = self.a[i], self.a[(i - 1) // 2]
            i = (i - 1) // 2

    def pop(self):
        top, last = self.a[0], self.a.pop()
        if self.a:
            self.a[0] = last
            i = 0
            while True:
                small = i
                for c in (2 * i + 1, 2 * i + 2):
                    if c < len(self.a) and self.a[c] < self.a[small]:
                        small = c
                if small == i:
                    break
                self.a[i], self.a[small] = self.a[small], self.a[i]
                i = small
        return top

h = MinHeap()
for n in (9, 4, 7, 1, 8, 2):
    h.push(n)
print([h.pop() for _ in range(6)])
