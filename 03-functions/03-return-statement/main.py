def square(n):
    return n * n

def shout(text):
    print(text.upper())

result = square(6)
print(result, square(result))
print(shout("hi"))

def sign(n):
    if n > 0:
        return "positive"
    if n < 0:
        return "negative"
    return "zero"

print(sign(5), sign(-2), sign(0))

def early(n):
    return n
    print("never runs")

print(early(3))
