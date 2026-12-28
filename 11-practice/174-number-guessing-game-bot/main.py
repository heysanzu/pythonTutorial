def guess_number(secret):
    lo, hi, tries = 1, 100, 0
    while True:
        tries += 1
        guess = (lo + hi) // 2
        if guess == secret:
            return tries
        if guess < secret:
            lo = guess + 1
        else:
            hi = guess - 1

print([(n, guess_number(n)) for n in (1, 50, 63, 99, 100)])
print("worst case:", max(guess_number(n) for n in range(1, 101)))
