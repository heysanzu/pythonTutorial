# defaultdict

## Definition
`defaultdict` is a dictionary that **creates a default value automatically** when you read a missing key, so you do not have to check first.

## Syntax
```python
from collections import defaultdict
groups = defaultdict(list)     # missing key -> []
counts = defaultdict(int)      # missing key -> 0
```

## Flowchart
```mermaid
flowchart TD
    A(["d[key]"]) --> B{"Is the key present?"}
    B -->|Yes| C["Return its value"]
    B -->|No| D["Call the factory, e.g. list()"]
    D --> E["Store the new default under the key"]
    E --> C
```

## Key points
- Perfect for grouping items and for counting.
- Reading a missing key adds it to the dictionary.
