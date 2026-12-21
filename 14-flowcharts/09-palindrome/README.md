# Palindrome Check

A palindrome reads the same forwards and backwards. Compare the number with its reverse.

```mermaid
flowchart TD
    A(["Start"]) --> B[/"Read n"/]
    B --> C["original = n, reverse = 0"]
    C --> D{"n > 0?"}
    D -->|Yes| E["digit = n % 10"]
    E --> F["reverse = reverse * 10 + digit"]
    F --> G["n = n // 10"]
    G --> D
    D -->|No| H{"original == reverse?"}
    H -->|Yes| I[/"Print Palindrome"/]
    H -->|No| J[/"Print Not palindrome"/]
    I --> K(["End"])
    J --> K
```

## Algorithm
1. Keep a copy of the number
2. Build the reverse by taking the last digit repeatedly
3. Compare the copy with the reverse
