count = 3
while count > 0:
    print(count)
    count -= 1
print("Liftoff")

n, total = 1, 0
while n <= 5:
    total += n
    n += 1
print("sum of 1 to 5:", total)

number = 12345
digits = 0
while number > 0:
    number //= 10
    digits += 1
print("digits:", digits)

x = 100
steps = 0
while x > 1:
    x //= 2
    steps += 1
print("halvings to reach 1:", steps)
