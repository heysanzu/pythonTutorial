# GCD (Euclid's Algorithm)

Replace (a, b) with (b, a % b) until b becomes 0. The answer is a.

```mermaid
flowchart TD
    A(["Start"]) --> B[/"Read a and b"/]
    B --> C{"b != 0?"}
    C -->|Yes| D["temp = b"]
    D --> E["b = a % b"]
    E --> F["a = temp"]
    F --> C
    C -->|No| G[/"Print a as the GCD"/]
    G --> Z(["End"])
```
