# Sum of Digits

Peel off the last digit with `% 10`, add it, then drop it with `// 10`.

```mermaid
flowchart TD
    A(["Start"]) --> B[/"Read n"/]
    B --> C["total = 0"]
    C --> D{"n > 0?"}
    D -->|Yes| E["digit = n % 10"]
    E --> F["total = total + digit"]
    F --> G["n = n // 10"]
    G --> D
    D -->|No| H[/"Print total"/]
    H --> Z(["End"])
```
