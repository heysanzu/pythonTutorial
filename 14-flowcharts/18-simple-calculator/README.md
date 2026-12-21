# Simple Calculator

A multi-way decision on the chosen operator.

```mermaid
flowchart TD
    A(["Start"]) --> B[/"Read a, operator, b"/]
    B --> C{"operator is +?"}
    C -->|Yes| P["result = a + b"]
    C -->|No| D{"operator is -?"}
    D -->|Yes| M["result = a - b"]
    D -->|No| E{"operator is *?"}
    E -->|Yes| X["result = a * b"]
    E -->|No| F{"operator is /?"}
    F -->|No| I[/"Print Invalid operator"/]
    F -->|Yes| G{"b == 0?"}
    G -->|Yes| Q[/"Print Cannot divide by zero"/]
    G -->|No| V["result = a / b"]
    P --> R[/"Print result"/]
    M --> R
    X --> R
    V --> R
    R --> Z(["End"])
    I --> Z
    Q --> Z
```
