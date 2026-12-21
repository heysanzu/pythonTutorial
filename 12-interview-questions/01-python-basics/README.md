# Python Basics Interview Questions

### Q1. What is Python and why is it popular?
Python is a high level, interpreted, dynamically typed language. It is popular because the syntax is close to plain English, the standard library is large, and it has strong libraries for web, automation, data science and AI.

### Q2. Is Python compiled or interpreted?
Both, in a way. Source code is compiled to bytecode (`.pyc`) and the Python Virtual Machine runs that bytecode. People call it interpreted because there is no separate manual compile step.

### Q3. What does dynamically typed mean?
You do not declare a type. The type belongs to the value, and a name can point to different types over time.

```python
x = 10
x = "ten"
print(type(x))
```

### Q4. What is the difference between `==` and `is`?
`==` compares values. `is` checks whether both names point to the same object in memory.

```python
a = [1, 2]
b = [1, 2]
print(a == b, a is b)
```

### Q5. What are mutable and immutable types?
Mutable objects can change after creation: list, dict, set. Immutable ones cannot: int, float, str, tuple, frozenset, bytes.

### Q6. What is PEP 8?
The official style guide: 4 spaces for indentation, `snake_case` for functions and variables, `CamelCase` for classes, lines under about 79 characters.

### Q7. How does Python handle indentation?
Indentation defines blocks. It is part of the syntax, so inconsistent indentation raises `IndentationError`.

### Q8. What is the difference between a list and an array?
A list holds any mix of types. The `array` module and NumPy arrays hold one type, which uses less memory and allows fast math.

### Q9. What are `*args` and `**kwargs`?
`*args` collects extra positional arguments into a tuple. `**kwargs` collects extra keyword arguments into a dict.

### Q10. What is the difference between `break`, `continue` and `pass`?
`break` leaves the loop. `continue` skips to the next iteration. `pass` does nothing and only fills an empty block.

### Q11. What are f-strings?
Strings prefixed with `f` that evaluate expressions inside braces: `f"{name} is {age + 1} next year"`. They are faster and more readable than `%` or `.format()`.

### Q12. What is the walrus operator?
`:=` assigns and returns a value in one expression (Python 3.8+).

```python
if (n := len("python")) > 5:
    print(n)
```

### Q13. How do you swap two variables?
`a, b = b, a`

### Q14. What is `__name__ == "__main__"` for?
It runs code only when the file is executed directly, not when it is imported.
