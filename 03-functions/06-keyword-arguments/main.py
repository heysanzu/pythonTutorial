def book(city, nights=1, breakfast=False):
    return f"{city}: {nights} night(s), breakfast={breakfast}"

print(book("Goa"))
print(book("Goa", nights=3, breakfast=True))
print(book(nights=2, city="Delhi"))

def connect(host, *, port=80, secure=False):
    return f"{host}:{port} secure={secure}"

print(connect("example.com", port=443, secure=True))
try:
    connect("example.com", 443)
except TypeError as error:
    print("TypeError:", error)

print("a", "b", "c", sep="-", end="!\n")
