class Counter:
    created = 0

    def __init__(self, start=0, low=0, high=10):
        self.value, self.low, self.high = start, low, high
        Counter.created += 1

    def up(self):
        self.value = min(self.value + 1, self.high)
        return self

    def down(self):
        self.value = max(self.value - 1, self.low)
        return self

    def __repr__(self):
        return f"Counter({self.value})"

a = Counter()
a.up().up().up().down()
b = Counter(start=9)
b.up().up()
print(a, b, Counter.created)
