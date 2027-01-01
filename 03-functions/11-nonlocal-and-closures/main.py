def make_counter():
    count = 0
    def step():
        nonlocal count
        count += 1
        return count
    return step

a = make_counter()
b = make_counter()
print(a(), a(), a(), b())

def multiplier(factor):
    return lambda x: x * factor

double, triple = multiplier(2), multiplier(3)
print(double(10), triple(10))

def make_accumulator():
    total = 0
    def add(n):
        nonlocal total
        total += n
        return total
    return add

acc = make_accumulator()
print(acc(5), acc(10), acc(1))
