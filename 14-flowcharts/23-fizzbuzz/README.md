# FizzBuzz

For each number from 1 to n, print Fizz, Buzz, FizzBuzz or the number.

```mermaid
flowchart TD
    A(["Start"]) --> B[/"Read n"/]
    B --> C["i = 1"]
    C --> D{"i <= n?"}
    D -->|No| Z(["End"])
    D -->|Yes| E{"i % 15 == 0?"}
    E -->|Yes| F[/"Print FizzBuzz"/]
    E -->|No| G{"i % 3 == 0?"}
    G -->|Yes| H[/"Print Fizz"/]
    G -->|No| I{"i % 5 == 0?"}
    I -->|Yes| J[/"Print Buzz"/]
    I -->|No| K[/"Print i"/]
    F --> L["i = i + 1"]
    H --> L
    J --> L
    K --> L
    L --> D
```
