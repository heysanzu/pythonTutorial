# Dictionaries

## Definition
A **dictionary** stores **key: value** pairs. You look up a value by its key instead of by a position. Keys are unique and must be immutable (strings, numbers, tuples).

## Syntax
```python
student = {"name": "Sam", "age": 21}
student["name"]            # read
student["city"] = "Patna"  # add or change
del student["age"]         # delete
```

## Flowchart
```mermaid
flowchart TD
    A(["d[key]"]) --> B{"Is the key in the dictionary?"}
    B -->|Yes| C["Return the stored value"]
    B -->|No| D["KeyError"]
    A2(["d.get(key, default)"]) --> E{"Is the key in the dictionary?"}
    E -->|Yes| C
    E -->|No| F["Return the default instead"]
```

## Key points
- Since Python 3.7 a dictionary remembers insertion order.
- `d.get(key, default)` never raises an error.
- `key in d` checks keys, not values.
