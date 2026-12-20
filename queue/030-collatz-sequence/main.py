def collatz(n):
    steps = [n]
    while n != 1:
        n = n // 2 if n % 2 == 0 else 3 * n + 1
        steps.append(n)
    return steps

print(collatz(6))
print(collatz(27)[:12], "...", len(collatz(27)) - 1, "steps")

longest = max(range(1, 10000), key=lambda n: len(collatz(n)))
print("longest under 10000:", longest, len(collatz(longest)) - 1, "steps")
