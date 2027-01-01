def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"

print(greet("Sam"))
print(greet("Sam", "Welcome"))

def power(base, exponent=2):
    return base ** exponent

print(power(5), power(5, 3))

def bad_append(item, bucket=[]):
    bucket.append(item)
    return bucket

print(bad_append(1), bad_append(2))

def good_append(item, bucket=None):
    if bucket is None:
        bucket = []
    bucket.append(item)
    return bucket

print(good_append(1), good_append(2))
