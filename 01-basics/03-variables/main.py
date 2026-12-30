age = 21
name = "Shahnewaz"
price = 99.5

print(name, age, price)

age = 22
print("after reassignment:", age)

a = b = 0
x, y = 10, 20
x, y = y, x
print(a, b, x, y)

language = "Python"
language = 3.12
print(language, type(language).__name__)

first_name = "Ana"
FIRST_NAME = "Raj"
print(first_name, FIRST_NAME, first_name == FIRST_NAME)
