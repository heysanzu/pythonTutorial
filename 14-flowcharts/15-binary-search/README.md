# Binary Search

Find a value in a **sorted** list by halving the search range each step.

```mermaid
flowchart TD
    A(["Start"]) --> B[/"Read sorted list and target"/]
    B --> C["low = 0, high = n - 1"]
    C --> D{"low <= high?"}
    D -->|No| N[/"Print Not found"/]
    D -->|Yes| E["mid = (low + high) // 2"]
    E --> F{"list[mid] == target?"}
    F -->|Yes| Y[/"Print Found at mid"/]
    F -->|No| G{"list[mid] < target?"}
    G -->|Yes| H["low = mid + 1"]
    G -->|No| I["high = mid - 1"]
    H --> D
    I --> D
    Y --> Z(["End"])
    N --> Z
```
