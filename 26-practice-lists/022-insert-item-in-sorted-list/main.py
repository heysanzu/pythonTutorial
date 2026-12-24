import bisect

data = [10, 20, 30, 40]
for n in (25, 5, 50):
    bisect.insort(data, n)
    print(n, "->", data)
