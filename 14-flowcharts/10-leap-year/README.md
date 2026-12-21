# Leap Year

A year is a leap year if it is divisible by 4, except century years, which must be divisible by 400.

```mermaid
flowchart TD
    A(["Start"]) --> B[/"Read year"/]
    B --> C{"year % 400 == 0?"}
    C -->|Yes| L[/"Print Leap year"/]
    C -->|No| D{"year % 100 == 0?"}
    D -->|Yes| N[/"Print Not a leap year"/]
    D -->|No| E{"year % 4 == 0?"}
    E -->|Yes| L
    E -->|No| N
    L --> Z(["End"])
    N --> Z
```

## Algorithm
1. If divisible by 400, it is a leap year
2. Else if divisible by 100, it is not
3. Else if divisible by 4, it is
4. Otherwise it is not
