def power(base, exponent):
    return base ** exponent

print(power(2, 10), power(3, 2), power(exponent=2, base=5))

def add_item(items, item):
    items.append(item)

cart = ["pen"]
add_item(cart, "book")
print(cart)

try:
    power(2)
except TypeError as error:
    print("TypeError:", error)
try:
    power(1, 2, 3)
except TypeError as error:
    print("TypeError:", error)
