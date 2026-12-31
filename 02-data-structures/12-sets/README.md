# Sets

## Definition
A **set** is an unordered collection of **unique** items, written with curly brackets. Adding a value that is already there changes nothing.

## Syntax
```python
colours = {"red", "green", "blue"}
empty = set()              # {} makes an empty dictionary!
unique = set([1, 1, 2, 3])
```

## Flowchart
```mermaid
flowchart TD
    A(["add(value)"]) --> B{"Is the value already in the set?"}
    B -->|Yes| C["Nothing changes"]
    B -->|No| D["The value is added"]
    C --> E(["Set has only unique items"])
    D --> E
```

## Key points
- No indexes and no fixed order.
- Items must be hashable: numbers, strings and tuples are fine, lists are not.
- Membership tests (`x in s`) are very fast.
