# namedtuple

## Definition
`namedtuple` creates a tuple whose items also have **names**. It is a light, readable record that is still immutable.

## Syntax
```python
from collections import namedtuple
Point = namedtuple("Point", ["x", "y"])
p = Point(3, 4)
p.x, p[1]
```

## Flowchart
```mermaid
flowchart TD
    A(["namedtuple('Point', ['x', 'y'])"]) --> B["A new class Point is created"]
    B --> C["Point(3, 4) builds one record"]
    C --> D{"How do you read it?"}
    D -->|"By name"| E["p.x"]
    D -->|"By position"| F["p[0]"]
```

## Key points
- It uses less memory than a dictionary.
- `_replace()` returns a changed copy, `_asdict()` converts to a dictionary.
