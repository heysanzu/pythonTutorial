def is_armstrong(n):
    digits = len(str(n))
    temp, total = n, 0
    while temp > 0:
        d = temp % 10
        total += d ** digits
        temp //= 10
    return total == n

for n in (153, 370, 371, 154, 9474):
    print(n, "Armstrong" if is_armstrong(n) else "Not Armstrong")
