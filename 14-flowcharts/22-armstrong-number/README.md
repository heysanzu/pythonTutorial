# Armstrong Number

A number equal to the sum of its digits, each raised to the power of the number of digits. Example: 153 = 1^3 + 5^3 + 3^3.

```mermaid
flowchart TD
    A(["Start"]) --> B[/"Read n"/]
    B --> C["digits = number of digits in n"]
    C --> D["temp = n, total = 0"]
    D --> E{"temp > 0?"}
    E -->|Yes| F["d = temp % 10"]
    F --> G["total = total + d ** digits"]
    G --> H["temp = temp // 10"]
    H --> E
    E -->|No| I{"total == n?"}
    I -->|Yes| Y[/"Print Armstrong"/]
    I -->|No| N[/"Print Not Armstrong"/]
    Y --> Z(["End"])
    N --> Z
```
