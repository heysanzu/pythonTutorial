cache = {}
calls = 0

def slow_square(n):
    global calls
    if n not in cache:
        calls += 1
        cache[n] = n * n
    return cache[n]

for n in (4, 5, 4, 4, 5, 6):
    slow_square(n)
print(cache, "computed", calls, "times")
