# Python Syntax Cheat Sheet

The core syntax of Python on one page: types, operators, conditions, loops and input and output.

## Basic types
| Type | Example | Notes |
|------|---------|-------|
| `int` | `42`, `1_000_000` | unlimited size |
| `float` | `3.14`, `1e-3` | binary decimal, so `0.1 + 0.2` is not exact |
| `str` | `"hi"`, `'hi'` | immutable text |
| `bool` | `True`, `False` | subclass of int |
| `None` | `None` | means "no value" |
| `complex` | `2 + 3j` | real and imaginary parts |

## Operators
| Operator | Meaning | Example |
|----------|---------|---------|
| `+ - * /` | add, subtract, multiply, divide | `7 / 2` is `3.5` |
| `//` | floor division | `7 // 2` is `3` |
| `%` | remainder | `7 % 2` is `1` |
| `**` | power | `2 ** 10` is `1024` |
| `== != < > <= >=` | comparison | `3 >= 3` is `True` |
| `and or not` | logic | `x > 0 and x < 10` |
| `in`, `not in` | membership | `"a" in "cat"` |
| `is`, `is not` | same object | `x is None` |

## Conditions
```python
if score >= 90:
    grade = "A"
elif score >= 75:
    grade = "B"
else:
    grade = "C"

label = "pass" if score >= 40 else "fail"
```

## Loops
```python
for i in range(5):          # 0 to 4
    print(i)

while count > 0:
    count -= 1

for item in items:
    if item == "stop":
        break               # leave the loop
    if item == "skip":
        continue            # next item
```

## Input, output and conversion
| Task | Code |
|------|------|
| Print | `print("a", "b", sep="-", end="")` |
| Read text | `name = input("Name: ")` |
| To int or float | `int("5")`, `float("2.5")` |
| To text | `str(42)` |
| Format a number | `f"{3.14159:.2f}"` gives `3.14` |
| Check the type | `type(x)`, `isinstance(x, int)` |
| Assign several | `a, b = 1, 2` |
| Swap | `a, b = b, a` |
