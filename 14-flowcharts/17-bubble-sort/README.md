# Bubble Sort

Compare neighbours and swap them if they are in the wrong order. The largest value moves to the end each pass.

```mermaid
flowchart TD
    A(["Start"]) --> B[/"Read list of n items"/]
    B --> C["pass = 0"]
    C --> D{"pass < n - 1?"}
    D -->|No| P[/"Print sorted list"/]
    D -->|Yes| E["j = 0"]
    E --> F{"j < n - pass - 1?"}
    F -->|No| G["pass = pass + 1"]
    G --> D
    F -->|Yes| H{"list[j] > list[j+1]?"}
    H -->|Yes| I["Swap list[j] and list[j+1]"]
    H -->|No| J["j = j + 1"]
    I --> J
    J --> F
    P --> Z(["End"])
```
