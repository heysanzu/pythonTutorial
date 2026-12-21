# Temperature Converter

The user chooses a direction, then the matching formula runs.

```mermaid
flowchart TD
    A(["Start"]) --> B[/"Read choice and temperature t"/]
    B --> C{"choice == 1?"}
    C -->|Yes| D["f = t * 9 / 5 + 32"]
    C -->|No| E{"choice == 2?"}
    E -->|Yes| F["c = (t - 32) * 5 / 9"]
    E -->|No| G[/"Print Invalid choice"/]
    D --> H[/"Print result"/]
    F --> H
    H --> Z(["End"])
    G --> Z
```
