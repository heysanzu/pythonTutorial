nums = list(range(1, 11))
print(list(filter(lambda n: n % 2 == 0, nums)))
print(list(filter(lambda n: n > 5, nums)))
print(list(filter(None, [0, 1, "", "a", None, [], [0]])))
print(list(filter(str.isdigit, ["12", "ab", "7", "x1"])))

def is_prime(n):
    return n > 1 and all(n % d for d in range(2, int(n ** 0.5) + 1))

print(list(filter(is_prime, range(30))))
print([n for n in nums if n % 3 == 0])
