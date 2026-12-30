for n in [3, 5, 7]:
    if n % 2 == 0:
        print("found an even number")
        break
else:
    print("no even number found")

for n in [3, 6, 7]:
    if n % 2 == 0:
        print("found an even number:", n)
        break
else:
    print("no even number found")

def is_prime(n):
    for d in range(2, int(n ** 0.5) + 1):
        if n % d == 0:
            return False
    return n > 1

for n in range(10, 20):
    for d in range(2, n):
        if n % d == 0:
            break
    else:
        print(n, "is prime")

count = 0
while count < 3:
    count += 1
else:
    print("while loop ended normally at", count)
