class MaxStack:
    def __init__(self):
        self.items, self.maxes = [], []

    def push(self, x):
        self.items.append(x)
        self.maxes.append(max(x, self.maxes[-1]) if self.maxes else x)

    def pop(self):
        self.maxes.pop()
        return self.items.pop()

    def maximum(self):
        return self.maxes[-1]

s = MaxStack()
for n in (3, 1, 7, 4):
    s.push(n)
    print("pushed", n, "max", s.maximum())
s.pop(); s.pop()
print("after two pops max", s.maximum())
