for i in range(1, 6):
    print(i, end=" ")
print()

fruits = ["apple", "banana", "mango"]
for index, fruit in enumerate(fruits, start=1):
    print(index, fruit)

prices = [40, 25, 60]
for fruit, price in zip(fruits, prices):
    print(f"{fruit}: {price}")

count = 3
while count > 0:
    print("countdown", count)
    count -= 1

for n in range(2, 20):
    if all(n % d for d in range(2, int(n ** 0.5) + 1)):
        print(n, end=" ")
print()
