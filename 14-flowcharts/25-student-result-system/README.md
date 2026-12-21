# Student Result System

Combines input, a loop, calculation and a decision. Typical for college practicals.

```mermaid
flowchart TD
    A(["Start"]) --> B["total = 0, i = 1"]
    B --> C{"i <= 5?"}
    C -->|Yes| D[/"Read marks of subject i"/]
    D --> E["total = total + marks"]
    E --> F["i = i + 1"]
    F --> C
    C -->|No| G["percentage = total / 5"]
    G --> H{"percentage >= 40?"}
    H -->|Yes| I[/"Print Pass with percentage"/]
    H -->|No| J[/"Print Fail with percentage"/]
    I --> Z(["End"])
    J --> Z
```

## Algorithm
1. Repeat five times: read marks and add to the total
2. Compute the percentage
3. Pass when it is 40 or more
