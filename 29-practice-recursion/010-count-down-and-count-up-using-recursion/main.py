def count(n):
    if n == 0:
        return
    print("down", n)
    count(n - 1)
    print("up  ", n)

count(3)
