# Largest of Three Numbers

Compare step by step until the biggest is found.

```mermaid
flowchart TD
    A(["Start"]) --> B[/"Read a, b, c"/]
    B --> C{"a >= b and a >= c?"}
    C -->|Yes| D[/"Print a"/]
    C -->|No| E{"b >= c?"}
    E -->|Yes| F[/"Print b"/]
    E -->|No| G[/"Print c"/]
    D --> H(["End"])
    F --> H
    G --> H
```

## Algorithm
1. Read a, b and c
2. If a is at least as big as both others, a is the largest
3. Otherwise compare b and c, and the bigger one is the largest
