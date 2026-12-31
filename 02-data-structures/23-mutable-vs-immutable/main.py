a = [1, 2]
b = a
b.append(3)
print(a, b, a is b)

s = "hello"
t = s
s += " world"
print(s, t, s is t)

x = 10
print(id(x) == id(10))
x += 1
print(x)

def add_item(items):
    items.append("new")

data = ["old"]
add_item(data)
print(data)

try:
    {[1, 2]: "list as a key"}
except TypeError as error:
    print("TypeError:", error)
