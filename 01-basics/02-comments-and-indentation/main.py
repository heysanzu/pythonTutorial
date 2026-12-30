# This line is a comment, Python skips it
print("comments are ignored")  # this part is ignored too

"""
A triple quoted string that is not stored in a variable
works like a multi-line note.
"""

def greet(name):
    """Return a greeting. This first string is the docstring."""
    return f"Hello, {name}"

score = 72
if score >= 40:
    print("block starts here")
    print("this line is in the same block")
    if score >= 70:
        print("a deeper block has more indentation")
print("back at the left edge, outside the blocks")
print(greet.__doc__)
