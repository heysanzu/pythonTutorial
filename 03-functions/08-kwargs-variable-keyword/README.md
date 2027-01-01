# **kwargs: Any Number of Keyword Arguments

## Definition
Writing `**kwargs` lets a function accept **any number of keyword arguments**. Python collects them in a dictionary called `kwargs`.

## Syntax
```python
def profile(**kwargs):
    for key, value in kwargs.items():
        print(key, value)

profile(name="Sam", age=21)
```

## Flowchart
```mermaid
flowchart TD
    A(["profile(name='Sam', age=21)"]) --> B["Every name=value pair is collected"]
    B --> C["kwargs = {'name': 'Sam', 'age': 21}"]
    C --> D["Loop over kwargs.items()"]
    D --> E(["Use each key and value"])
```

## Key points
- Use `**dictionary` in a call to spread a dictionary into keyword arguments.
- You can combine everything: `def f(a, *args, key=1, **kwargs)`.
