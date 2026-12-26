import doctest

def double(n):
    """Return n doubled.

    >>> double(4)
    8
    >>> double(-1.5)
    -3.0
    """
    return n * 2

print(doctest.testmod())
