def greet(name, greeting="Hello"):
    """Return a greeting message."""
    return f"{greeting}, {name}!"

print(greet("Sam"))
print(greet("Sam", greeting="Hi"))

def total(*numbers):
    return sum(numbers)

print(total(1, 2, 3, 4))

def profile(**details):
    for key, value in details.items():
        print(key, value)

profile(name="Sam", role="student")

def append_item(item, bucket=None):
    if bucket is None:
        bucket = []
    bucket.append(item)
    return bucket

print(append_item(1), append_item(2))
