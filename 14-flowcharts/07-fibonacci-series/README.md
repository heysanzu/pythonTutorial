# Fibonacci Series

Each number is the sum of the two before it: 0, 1, 1, 2, 3, 5, 8 ...

```mermaid
flowchart TD
    A(["Start"]) --> B[/"Read n"/]
    B --> C["a = 0, b = 1, count = 0"]
    C --> D{"count < n?"}
    D -->|Yes| E[/"Print a"/]
    E --> F["next = a + b"]
    F --> G["a = b, b = next"]
    G --> H["count = count + 1"]
    H --> D
    D -->|No| I(["End"])
```

## Algorithm
1. Start with a = 0 and b = 1
2. Print a
3. Compute the next number as a + b, then shift: a takes b, b takes the sum
4. Repeat n times
