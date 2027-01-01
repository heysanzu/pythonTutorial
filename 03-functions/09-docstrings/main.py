def area(width, height):
    """Return the area of a rectangle.

    width and height must be numbers.
    """
    return width * height

print(area.__doc__)
print(area(4, 5))
print(len.__doc__.splitlines()[0])
print(str.upper.__doc__)

def no_docs():
    pass

print(no_docs.__doc__)
