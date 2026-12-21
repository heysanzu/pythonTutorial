# Viva: Functions and Modules

**Q1. What is a function?**
A named, reusable block of code that performs a task.

**Q2. How do you define and call one?**
```python
def greet(name):
    return "Hello " + name

print(greet("Sam"))
```

**Q3. What is the difference between parameters and arguments?**
Parameters are names in the definition. Arguments are the values passed in the call.

**Q4. What are the types of arguments?**
Positional, keyword, default, and variable length (`*args`, `**kwargs`).

**Q5. What does `return` do?**
Sends a value back to the caller and ends the function. Without it the function returns `None`.

**Q6. What is a recursive function?**
A function that calls itself, with a base case to stop.

**Q7. What is a lambda function?**
A small anonymous function written as `lambda x: x + 1`.

**Q8. What is the scope of a variable?**
The region where the name is visible: local, enclosing, global or built-in.

**Q9. What is a module?**
A `.py` file containing functions, classes and variables that can be imported.

**Q10. How do you import a module?**
`import math`, `from math import sqrt`, `import math as m`.

**Q11. What is a package?**
A folder of modules that contains an `__init__.py` file.

**Q12. What is a docstring?**
A string right after `def` or `class` that documents it, readable with `help()`.

**Q13. Name some built-in modules.**
`math`, `random`, `datetime`, `os`, `sys`, `json`, `re`, `collections`.
