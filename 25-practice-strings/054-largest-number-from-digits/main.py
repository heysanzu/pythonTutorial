n = 405219
digits = sorted(str(n))
first = next(i for i, d in enumerate(digits) if d != "0")
smallest = [digits[first]] + digits[:first] + digits[first + 1:]
print("smallest:", int("".join(smallest)))
print("largest: ", int("".join(reversed(digits))))
