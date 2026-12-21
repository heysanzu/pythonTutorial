# Linear Search

Check every item one by one until the target is found.

```mermaid
flowchart TD
    A(["Start"]) --> B[/"Read list and target"/]
    B --> C["i = 0"]
    C --> D{"i < length?"}
    D -->|No| N[/"Print Not found"/]
    D -->|Yes| E{"list[i] == target?"}
    E -->|Yes| Y[/"Print Found at i"/]
    E -->|No| F["i = i + 1"]
    F --> D
    Y --> Z(["End"])
    N --> Z
```
