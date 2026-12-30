age = 20
status = "adult" if age >= 18 else "minor"
print(status)

for n in (3, 8):
    print(n, "even" if n % 2 == 0 else "odd")

a, b = 14, 9
print("larger:", a if a > b else b)

marks = 35
print(f"Result: {'pass' if marks >= 40 else 'fail'}")

n = 0
print("positive" if n > 0 else "negative" if n < 0 else "zero")
