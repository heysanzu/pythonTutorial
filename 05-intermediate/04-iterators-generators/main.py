import itertools

def countdown(n):
    while n > 0:
        yield n
        n -= 1

print(list(countdown(5)))

def fibonacci():
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b

print(list(itertools.islice(fibonacci(), 10)))

class Repeat:
    def __init__(self, text, times):
        self.text, self.times = text, times

    def __iter__(self):
        return self

    def __next__(self):
        if self.times == 0:
            raise StopIteration
        self.times -= 1
        return self.text

print(list(Repeat("hi", 3)))
print(list(itertools.permutations([1, 2, 3], 2)))
